# -*- coding: utf-8 -*-
"""양도소득세 엔진 — 소득세법 §89·§95·§104 기반 확정적 계산.

입력(facts["capital_gains"]):
  asset_type: "HOUSE" | "PRESALE_RIGHT"(분양권) | "ASSOCIATION_RIGHT"(조합원입주권) | "OTHER"
  transfer_date, acquisition_date: "YYYY-MM-DD" (잔금 vs 등기 중 빠른 날)
  transfer_price, acquisition_price, necessary_expenses: int(원)
  holding_years, residence_years: 미입력 시 날짜로 산출 / 거주는 입력 필수
  acquired_in_regulated_area: bool — 취득 당시 조정지역 (거주요건 판정)
  regulated_at_transfer: bool — 양도 당시 조정지역 (다주택 중과 판정)
  household_house_count: int — 양도 당시 세대 주택수(양도주택 포함, 입주권·분양권 포함)
  unregistered: bool — 미등기양도
  pre_approval_gain: int|null — 입주권: 관리처분인가 전 양도차익(장특공 대상 구분)
  filing_date: "YYYY-MM-DD"|null — 2026.5.10~12.31 양도 중과주택의 신고일(2027.1.1 이후면 완화세율)
  related_party: bool / joint_with_spouse: bool / share_ratio: float — 10년 거주 기본공제·공제한도 안분
  special_case: {type, ...} — special_cases.py 참조
"""
from .common import Result, load_rules, parse_date, full_years_between, progressive_quick, fmt_won, track_rule
from . import special_cases


def _ltsd_rate_table1(rules, holding):
    t1 = rules["ltsd"]["table1"]
    if holding < t1["min_years"]:
        return 0.0
    return min(holding * t1["per_year"], t1["cap"])


def _ltsd_rate_table2(rules, holding, residence):
    lt = rules["ltsd"]
    hold_rate = min(holding * lt["table2_hold"]["per_year"], lt["table2_hold"]["cap"]) \
        if holding >= lt["table2_hold"]["min_years"] else 0.0
    res_rate = min(residence * lt["table2_reside"]["per_year"], lt["table2_reside"]["cap"]) \
        if residence >= lt["table2_reside"]["min_years"] else 0.0
    return hold_rate + res_rate


def _residence_rate(rd, year, holding, residence, one_house):
    """2028년 이후 양도 주택의 장기거주 소득공제율 (§95②). (공제율, 표 이름, 한도액)."""
    y = rd["2028"] if year == 2028 else rd["2029"]
    lived = residence if residence >= rd["min_residence_years"] else 0
    name = "table2" if one_house and lived else "table1"
    t = y[name]
    if holding < rd["min_holding_years"]:
        return 0.0, name, y["cap_amount"]
    h = min(holding * t["hold_per_year"], t["hold_cap"])
    r = min(lived * t["reside_per_year"], t["reside_cap"])
    return (h + r if t["mode"] == "sum" else max(h, r)), name, y["cap_amount"]


def _surcharge(cg, rules, trf_d, holding, res):
    """다주택 중과 가산세율과 근거 — 2027·2028년 한시 완화, 2026년 양도분 신고시점 특례."""
    hv, rl = rules["heavy"], rules["heavy_relief"]
    key = "surcharge_2house" if cg["household_house_count"] == 2 else "surcharge_3plus"
    if trf_d is None or holding < rl["assumed_min_holding_years"]:
        return hv[key], hv["basis"], "원칙 세율"
    for p in rl["periods"]:
        if parse_date(p["from"]) <= trf_d <= parse_date(p["to"]):
            res.warn("다주택 중과 완화 대상 주택(보유기간 등)은 대통령령 위임 — 시행령 공포 후 확정. 보유 2년 이상으로 가정했다.")
            track_rule(res, rl)
            return p[key], rl["basis"], "{}년 양도 한시 완화".format(trf_d.year)
    s = rl["sale_2026"]
    if parse_date(s["from"]) <= trf_d <= parse_date(s["to"]):
        filed = parse_date(cg.get("filing_date"))
        if filed and filed >= parse_date(s["filing_from"]):
            track_rule(res, rl)
            return s[key], rl["basis"], "2026년 양도·2027.1.1 이후 신고 완화"
        res.warn("이 양도는 {} 이후 예정·확정신고하면 중과 가산이 +{:.0f}%p로 낮아진다(부칙 §14②) — filing_date 확인, 예정신고기한 경과 가산세와 비교 필요.".format(
            s["filing_from"], s[key] * 100))
    return hv[key], hv["basis"], "유예 종료(2026-05-10 이후 양도분)"


def calculate(facts):
    rules = load_rules("capital_gains.json")
    cg = facts["capital_gains"]
    res = Result("양도소득세")

    tp = int(cg["transfer_price"])
    ap = int(cg["acquisition_price"])
    exp = int(cg.get("necessary_expenses", 0))
    asset = cg.get("asset_type", "HOUSE")
    acq_d = parse_date(cg.get("acquisition_date"))
    trf_d = parse_date(cg.get("transfer_date"))
    holding = cg.get("holding_years")
    if holding is None:
        holding = full_years_between(acq_d, trf_d)
    if holding is None:
        raise ValueError("보유기간 산출 불가 — 취득일·양도일 또는 holding_years 입력 필요")
    residence = cg.get("residence_years", 0) or 0

    gain = tp - ap - exp
    res.step("① 양도차익", fmt_won(gain), "소득세법 §95①",
             "양도가액 {} − 취득가액 {} − 필요경비 {}".format(fmt_won(tp), fmt_won(ap), fmt_won(exp)))
    res.warn("필요경비는 자본적 지출(샷시·확장·보일러 등)과 취득·양도 중개보수, 신고비용만 인정 — 도배·장판 등 수익적 지출은 배제(수동 검증 필요).")
    if gain <= 0:
        res.total = 0
        res.step("⑥ 총 부담세액", "0원", None, "양도차손 — 납부세액 없음(동일 자산그룹 내 통산 가능)")
        return res

    # ── ② 비과세 판정 (특례 결정 트리 — special_cases.py) ─────────
    verdict = special_cases.determine_exemption(cg, rules)
    for w in verdict["warnings"]:
        res.warn(w)
    for c in verdict["citations"]:
        res.cite(c)
    exempt = verdict["eligible"]
    ex_rule = rules["exemption"]
    res.step("② 비과세 판정", "충족" if exempt else "미충족", ex_rule["basis"], verdict["reasons"][0])

    threshold = ex_rule["high_price_threshold"]
    if exempt and tp <= threshold:
        res.total = 0
        res.step("⑥ 총 부담세액", "0원", ex_rule["basis"], "양도가액 12억 이하 전액 비과세")
        res.extra = {"비과세": True}
        return res

    # ── ③ 과세대상 양도차익 (고가주택 안분) + 장특공 ─────────────
    surcharge = 0.0
    heavy_applied = False
    hv = rules["heavy"]
    if exempt:
        taxable_gain = int(gain * (tp - threshold) / tp)
        res.step("③-1 고가주택 안분 과세차익", fmt_won(taxable_gain), ex_rule["basis"],
                 "전체 차익 × (양도가액−12억)/양도가액")
    else:
        taxable_gain = gain
        # 다주택 조정지역 중과 판정 (유예 종료: 2026-05-09 양도분까지 배제)
        if (asset == "HOUSE" and cg.get("regulated_at_transfer")
                and cg.get("household_house_count", 1) >= 2 and not cg.get("unregistered")):
            suspended = (trf_d is not None
                         and trf_d <= parse_date(hv["suspension_last_transfer_date"])
                         and holding >= hv["suspension_requires_holding_years"])
            if suspended:
                res.step("③-0 다주택 중과", "한시 배제(유예) 적용", hv["basis"],
                         "2026-05-09까지 양도분 + 보유 2년 이상 (시행령 §167의3①12호의2)")
            else:
                heavy_applied = True
                surcharge, sur_basis, why = _surcharge(cg, rules, trf_d, holding, res)
                res.step("③-0 다주택 중과", "+{:.0f}%p 가산·장특공 배제".format(surcharge * 100), sur_basis,
                         "{} — 조정지역 {}주택".format(why, cg["household_house_count"]))
                if trf_d and trf_d <= parse_date(hv["grace_watch_until"]):
                    res.warn("토지거래허가·매매계약 관련 경과조치(최장 2026-11-09)에 해당하면 중과 배제 가능 — 시행령 §167의3①12호의2 나·다목 확인 필요(wiki/tax/11).")
        track_rule(res, hv)

    # 장기보유특별공제
    lt = rules["ltsd"]
    ltsd_rate = 0.0
    ltsd_base = taxable_gain
    ltsd_cap = None
    rd = rules["residence_deduction"]
    residence_law = trf_d is not None and trf_d >= parse_date(rd["from"])
    if cg.get("unregistered"):
        res.step("③-2 장기보유특별공제", "배제", rules["unregistered"]["basis"], "미등기양도자산")
        track_rule(res, rules["unregistered"])
    elif heavy_applied:
        res.step("③-2 장기보유특별공제", "배제", hv["basis"], "중과 대상은 장특공 배제(§95② 본문)")
    elif asset == "PRESALE_RIGHT":
        res.step("③-2 장기보유특별공제", "비대상", lt["basis"], "분양권은 토지·건물이 아님")
    elif asset == "ASSOCIATION_RIGHT":
        pre_gain = cg.get("pre_approval_gain")
        if pre_gain is None:
            res.step("③-2 장기보유특별공제", "미적용(자료 부족)", lt["basis"],
                     "입주권은 관리처분인가 '전' 양도차익에만 적용(조심 2022서8211) — pre_approval_gain 입력 시 반영")
            res.warn("입주권 장특공: 관리처분인가 전/후 양도차익 구분 자료가 없어 공제를 0으로 처리 — 세액이 과대계상될 수 있다. 인가 전 차익을 확인해 재계산 권장.")
        else:
            ltsd_base = min(int(pre_gain), taxable_gain)
            if residence_law:  # 2028~ 종전주택도 거주기간 기준 (§95②)
                ltsd_rate, _, ltsd_cap = _residence_rate(rd, trf_d.year, holding, residence, False)
                track_rule(res, rd)
            else:
                ltsd_rate = _ltsd_rate_table1(rules, holding)
            res.step("③-2 장특공(입주권·인가 전 차익분)", "{:.0f}%".format(ltsd_rate * 100), lt["basis"],
                     "표1 — 인가 전 차익 {}에만 적용".format(fmt_won(ltsd_base)))
    elif residence_law and asset == "HOUSE":
        one = exempt or cg.get("household_house_count", 1) == 1
        ltsd_rate, tbl, ltsd_cap = _residence_rate(rd, trf_d.year, holding, residence, one)
        track_rule(res, rd)
        res.step("③-2 장기거주 소득공제({})".format("표2" if tbl == "table2" else "표1"),
                 "{:.0f}%".format(ltsd_rate * 100), rd["basis"],
                 "보유 {}년·거주 {}년 — 2028년부터 거주 중심(종전 장특공 폐지)".format(holding, residence))
        res.warn("장기거주 소득공제의 1세대1주택 범위·부득이한 비거주 인정(최대 4년)은 시행령 공포 후 확정.")
    elif holding >= lt["table1"]["min_years"]:
        if exempt or (cg.get("household_house_count", 1) == 1):
            if residence >= lt["table2_requires_residence_years"]:
                ltsd_rate = _ltsd_rate_table2(rules, holding, residence)
                res.step("③-2 장기보유특별공제(표2)", "{:.0f}%".format(ltsd_rate * 100), lt["basis"],
                         "보유 {}년 + 거주 {}년 (각 연 4%, 합산 최대 80%)".format(holding, residence))
            else:
                ltsd_rate = _ltsd_rate_table1(rules, holding)
                res.step("③-2 장기보유특별공제(표1)", "{:.0f}%".format(ltsd_rate * 100), lt["basis"],
                         "거주 2년 미만 → 표2 배제, 표1 적용(최대 30%) — wiki/tax/12 함정")
        else:
            ltsd_rate = _ltsd_rate_table1(rules, holding)
            res.step("③-2 장기보유특별공제(표1)", "{:.0f}%".format(ltsd_rate * 100), lt["basis"],
                     "보유 {}년 × 연 2%".format(holding))
    else:
        res.step("③-2 장기보유특별공제", "0% (보유 3년 미만)", lt["basis"])
    track_rule(res, lt)

    ltsd_amount = int(ltsd_base * ltsd_rate)
    if ltsd_cap is not None:
        # 한도는 §95② 공제액에 먼저 걸고, 그 뒤 12억 초과분으로 안분한다(영 §160①2호 문언)
        over = (tp - threshold) / tp if exempt else 1.0
        ltsd_cap = int(round(ltsd_cap * cg.get("share_ratio", 1.0) * over))
        if ltsd_amount > ltsd_cap:
            ltsd_amount = ltsd_cap
            if over < 1:
                res.warn("고가주택 공제 한도를 12억 초과분 안분 전에 적용했다(현행 영 §160① 문언) — 반대 순서면 세액이 줄어든다. 2028년용 시행령 공포 후 확정.")
            res.step("③-3 공제 한도", fmt_won(ltsd_cap), rd["basis"], "§95⑤ 연간·주택별 한도(공유는 지분 안분)")
    income = taxable_gain - ltsd_amount
    bd = rules["basic_deduction"]
    deduction = 0 if cg.get("unregistered") else bd["amount"]
    track_rule(res, bd)
    lb = rules["long_residence_basic_deduction"]
    if (exempt and trf_d is not None and trf_d >= parse_date(lb["from"])
            and residence >= lb["min_residence_years"] and tp <= lb["price_cap"]
            and not cg.get("related_party")):
        deduction = lb["amount"]
        if not cg.get("joint_with_spouse"):
            deduction = max(int(deduction * cg.get("share_ratio", 1.0)), bd["amount"])
        track_rule(res, lb)
    base = max(income - deduction, 0)
    res.step("④ 과세표준", fmt_won(base), bd["basis"],
             "양도소득금액 {} − 기본공제 {} (연 1회)".format(fmt_won(income), fmt_won(deduction)))

    # ── ⑤ 세율 적용 (비교과세: 해당 세율 중 큰 세액 — §104① 후단) ──
    br = rules["brackets"]
    st = rules["short_term"]
    track_rule(res, br)
    candidates = []
    if cg.get("unregistered"):
        candidates.append((int(base * rules["unregistered"]["rate"]), "미등기 70%", rules["unregistered"]["basis"]))
    elif asset == "PRESALE_RIGHT":
        track_rule(res, st)
        rate = st["presale_under_1y"] if holding < 1 else st["presale_over_1y"]
        candidates.append((int(base * rate), "분양권 {}%".format(int(rate * 100)), st["basis"]))
    else:
        tax_prog, applied_rate = progressive_quick(base, br["table"], surcharge)
        label = "기본누진 {:.0f}%".format(applied_rate * 100) + ("(중과 +{}%p 포함)".format(int(surcharge * 100)) if surcharge else "")
        candidates.append((tax_prog, label, br["basis"] + (" · " + hv["basis"] if surcharge else "")))
        if holding < 2:
            track_rule(res, st)
            kind = "house" if asset in ("HOUSE", "ASSOCIATION_RIGHT") else "other"
            rate = st[kind + "_under_1y"] if holding < 1 else st[kind + "_1_to_2y"]
            candidates.append((int(base * rate), "단기 {}%".format(int(rate * 100)), st["basis"]))

    tax, rate_label, rate_basis = max(candidates, key=lambda c: c[0])
    if len(candidates) > 1:
        res.step("⑤-0 비교과세", " vs ".join("{}({})".format(c[1], fmt_won(c[0])) for c in candidates),
                 "소득세법 §104① 후단·§104⑦ 후단", "큰 세액 적용")
    res.step("⑤ 산출세액", fmt_won(tax), rate_basis, rate_label)

    local = int(tax * rules["local_income_tax_ratio"])
    res.step("⑤-1 지방소득세", fmt_won(local), "지방세법 §103의3", "양도소득세의 10%")

    total = tax + local
    res.total = total
    res.step("⑥ 총 부담세액", fmt_won(total), None, "양도소득세 + 지방소득세")
    res.extra = {"양도차익": gain, "과세대상차익": taxable_gain, "장특공률": ltsd_rate,
                 "장특공액": ltsd_amount, "과세표준": base, "산출세액": tax,
                 "지방소득세": local, "비과세": False, "중과적용": heavy_applied}
    res.warn(rules["filing_deadline"] + " — 1천만원 초과 시 분납 가능(참고값).")
    res.warn("10원 미만 절사 등 단수처리 미적용 — 신고서 작성 시 별도 반영 필요.")
    return res
