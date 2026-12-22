# -*- coding: utf-8 -*-
"""보유세 엔진 — 재산세(지방세법, 참고값) + 종합부동산세(종부세법, wiki/tax/05 검증).

입력(facts["holding"]):
  taxpayer: "INDIVIDUAL" | "CORPORATION"
  official_prices: [int, ...] — 납세의무자(인별) 보유 주택의 공시가격 목록
  house_count: int — 인별 주택수(종부세 세율표 선택 — 2주택 이하 vs 3주택 이상, 조정지역 무관)
  is_one_household_one_house: bool — 1세대1주택자 여부(단독명의 12억 공제·세액공제·재산세 특례)
  joint_special_applied: bool — 부부공동명의 1주택 특례 신청(§10의2, 9.16~9.30) → 1세대1주택자로 계산
  owner_age: int|null — 고령자 세액공제
  holding_years: int|null — 장기보유 세액공제
  prev_year_total_tax: int|null — 직전년도 총세액상당액(세부담상한 150%)
  exclusion_prices: [int, ...] — 합산배제 주택 공시가격(등록임대 등 — 합산에서 제외)

  tax_year: int|null — 과세연도(미입력 시 올해). 2027·2028년부터 공제·세율이 다르다(법률 제22153호)
  resident_official_price: int|null — 납세자가 거주하는 주택의 공시가격(0=어디에도 거주 안 함) [2027~]
  residence_years: int|null — 거주기간별 세액공제 [2027~]
  is_joint_one_house: bool — 부부 공동명의 1주택(특례 미신청 시 인별 9억/6억 공제) [2027~]
  any_regulated: bool — 조정대상지역 주택 보유 여부(공정시장가액비율 가정) [2028~]

과세기준일: 매년 6월 1일 소유자(잔금일 vs 등기접수일 중 빠른 날).
"""
from datetime import date

from .common import Result, load_rules, progressive_cumulative, fmt_won, track_rule


def _pick(value, table):
    """[[임계값, 결과], ...] 오름차순 테이블에서 value 이상인 마지막 결과."""
    out = 0.0
    for threshold, v in table:
        if value >= threshold:
            out = v
    return out


def _ratio_for_price(price, table):
    for limit, ratio in table:
        if limit is None or price <= limit:
            return ratio
    return table[-1][1]


def calculate(facts):
    rules = load_rules("holding.json")
    h = facts["holding"]
    res = Result("보유세(재산세+종부세)")
    pt = rules["property_tax"]
    ct = rules["cret"]
    track_rule(res, pt)
    year = int(h.get("tax_year") or date.today().year)
    if year >= 2027:
        by = rules["cret_by_year"]
        ct = {**ct, **by["2027" if year == 2027 else "2028"]}
        res.warn(by["fmv_note"])
    res.step("적용 과세연도", "{}년".format(year), ct["basis"], "과세기준일 6월 1일")
    track_rule(res, ct)

    prices = [int(p) for p in h.get("official_prices", [])]
    if not prices:
        raise ValueError("official_prices(공시가격 목록) 입력 필요")
    one_house = bool(h.get("is_one_household_one_house")) and len(prices) == 1
    corp = h.get("taxpayer") == "CORPORATION"

    # ── 재산세 (물건별 과세) — 참고값 ──────────────────────────
    prop_tax_sum = 0
    prop_base_sum = 0
    city_sum = 0
    edu_sum = 0
    for i, price in enumerate(prices):
        if one_house and not corp:
            # 43~45% 특례는 '2026년도 성립분' 한정 문언 — 연장 개정 전까지 2027년은 본문 60%
            ratio = (_ratio_for_price(price, pt["fair_market_ratio_one_house"]) if year <= 2026
                     else pt["fair_market_ratio_default"])
        else:
            ratio = pt["fair_market_ratio_default"]
        base = int(price * ratio)
        special = one_house and not corp and price <= pt["special_price_cap"]
        brackets = pt["brackets_special_one_house"] if special else pt["brackets_standard"]
        tax = progressive_cumulative(base, brackets)
        city = int(base * pt["city_area_rate"])
        edu = int(tax * pt["local_education_ratio"])
        prop_tax_sum += tax
        prop_base_sum += base
        city_sum += city
        edu_sum += edu
        res.step("재산세 [주택{}] 과표 {} (공정비율 {:.0%}{})".format(
            i + 1, fmt_won(base), ratio, "·특례세율" if special else ""),
            fmt_won(tax + city + edu), pt["basis"],
            "본세 {} + 도시지역분 {} + 지방교육세 {}".format(fmt_won(tax), fmt_won(city), fmt_won(edu)))
    prop_total = prop_tax_sum + city_sum + edu_sum
    res.step("재산세 합계", fmt_won(prop_total), pt["basis"], "7월·9월 1/2씩 분납")

    # ── 종합부동산세 (인별 전국 합산) — wiki/tax/05 검증값 ───────
    excl = [int(p) for p in h.get("exclusion_prices", [])]
    if excl:
        res.warn("합산배제 주택 {}건은 종부세 합산에서 제외 처리 — 9.16~9.30 합산배제 신고 요건(시행령 §3⑨) 확인 필요.".format(len(excl)))
    total_price = sum(prices)

    resident = h.get("resident_official_price")
    if year >= 2027 and not corp and resident is None:
        res.warn("거주주택 공시가격(resident_official_price) 미입력 — 비거주로 보아 공제를 작게(세액을 크게) 계산했다.")
    single = one_house or h.get("joint_special_applied")
    if corp:
        deduction = ct["deduction_corporation"]
        ded_label = "법인 0원"
    elif year >= 2027:
        who = "resident" if resident else "non_resident"
        ko = "거주" if resident else "비거주"
        if single:
            deduction = ct["deduction_one_house"][who]
            ded_label = "1세대1주택자 {} {}억".format(ko, deduction // 10 ** 8)
        elif h.get("is_joint_one_house"):
            deduction = ct["deduction_joint"][who]
            ded_label = "공동명의 1주택 {} 인별 {}억".format(ko, deduction // 10 ** 8)
            res.warn("공동명의 1주택은 각자 납세 합산액과 1인 납세 세액 중 적은 금액으로 부과할 수 있다(§10의2②) — joint_special_applied로도 계산해 비교할 것.")
        else:
            d = ct["deduction_other"]
            part = min((resident or 0) / total_price, 1)
            deduction = int(d["base"] + d["resident_part"] * part)
            ded_label = "4억+5억×거주주택 비중 {:.0%}".format(part)
    elif one_house or h.get("joint_special_applied"):
        deduction = ct["deduction_one_house_single"]
        ded_label = "1세대1주택자 12억" + ("(부부공동명의 특례 신청)" if h.get("joint_special_applied") else "")
        if h.get("joint_special_applied"):
            res.warn("부부공동명의 1주택자 특례는 9.16~9.30 관할세무서장 신청 요건(§10의2②) — 미신청 시 각자 9억 공제로 계산해야 한다.")
    else:
        deduction = ct["deduction_default"]
        ded_label = "일반 9억(인별)"

    cret_base = max(total_price - deduction, 0)
    count = int(h.get("house_count", len(prices)))
    fmv = ct["fair_market_ratio"]
    if (year >= 2027 and not single and not h.get("is_joint_one_house")
            and (count >= 3 or h.get("any_regulated"))):
        fmv = ct["fair_market_ratio_multi"]
    cret_base = int(round(cret_base * fmv))  # 부동소수 오차로 1원 깎이지 않게
    res.step("종부세 과세표준", fmt_won(cret_base), ct["basis"],
             "(공시합산 {} − 공제 {} [{}]) × 공정시장가액비율 {:.0%}".format(
                 fmt_won(total_price), fmt_won(deduction), ded_label, fmv))

    if cret_base <= 0:
        res.total = prop_total
        res.step("종부세", "0원", ct["basis"], "과세표준 0 이하")
        res.step("총 보유세", fmt_won(prop_total), None, "재산세만 부담")
        res.extra = {"재산세": prop_total, "종부세": 0}
        return res

    if corp:
        rate = ct["corporation_ge3"] if count >= 3 else ct["corporation_le2"]
        raw = int(cret_base * rate)
        res.step("종부세 산출세액(법인 단일세율 {:.1%})".format(rate), fmt_won(raw), ct["basis"])
    else:
        brackets = ct["brackets_ge3"] if count >= 3 else ct["brackets_le2"]
        raw = progressive_cumulative(cret_base, brackets)
        res.step("종부세 산출세액({}주택 세율표)".format("3+" if count >= 3 else "2이하"),
                 fmt_won(raw), ct["basis"], "조정대상지역 여부 무관(주택수 기준)")

    # 재산세액 공제 (§9③·영 §4의3①) = 부과 재산세 합계 × (종부세 과표×재산세 공정비율의 표준세액) ÷ (주택 합산 표준세액)
    # 집이 여러 채면 재산세는 채별로 낮은 누진구간을 타므로 분모(합산)가 부과액보다 커 공제가 줄어든다
    overlap_base = int(round(cret_base * pt["fair_market_ratio_default"]))
    numer = progressive_cumulative(overlap_base, pt["brackets_standard"])
    denom = progressive_cumulative(prop_base_sum, pt["brackets_standard"])
    overlap = min(int(round(prop_tax_sum * numer / denom)) if denom else 0, raw, prop_tax_sum)
    res.step("재산세액 공제(중복분)", "-" + fmt_won(overlap), "종부세법 §9③·영 §4의3①",
             "부과 재산세 {} × {} ÷ 합산 표준세액 {}".format(fmt_won(prop_tax_sum), fmt_won(numer), fmt_won(denom)))
    res.warn("재산세액 공제는 재산세 과세표준상한(§110③)·세부담상한 미반영 재산세로 계산 — 고지서의 재산세 본세와 다르면 공제액도 달라진다.")
    if one_house:
        res.warn("1세대1주택 공제 산식의 공정시장가액비율은 60%로 계산 — 43~45% 특례 비율을 쓰면 공제가 줄어 세액이 늘 수 있다(확인 필요).")
    after = raw - overlap

    # 1세대1주택자 세액공제 (고령자 + 장기보유, 합산 80% 한도)
    credit_rate = 0.0
    if (one_house or h.get("joint_special_applied")) and not corp:
        age_credit = _pick(h.get("owner_age") or 0, ct["age_credit"])
        hold_credit = _pick(h.get("holding_years") or 0, ct["holding_credit"])
        if year >= 2027:  # 거주기간 기준. 2027년만 보유기간 공제와 비교해 큰 쪽(§9⑨)
            hold_credit = max(hold_credit, _pick(h.get("residence_years") or 0, ct["residence_credit"]))
        credit_rate = min(age_credit + hold_credit, ct["credit_cap"])
        if credit_rate > 0:
            res.step("1세대1주택 세액공제", "-{:.0f}%".format(credit_rate * 100), ct["basis"],
                     "고령자 {:.0f}% + {} {:.0f}% (합산 한도 80%)".format(
                         age_credit * 100, "장기보유" if year <= 2026 else "장기거주(2027년은 보유와 비교)", hold_credit * 100))
        res.warn("세액공제는 거주자 한정(비거주자 배제 — 조심2009서2720). §8④ 의제 1주택(상속·지방저가 등)은 해당분 산출세액이 공제 기초에서 제외된다.")
    credit = after * credit_rate
    cap_amt = ct.get("credit_amount_cap")
    if cap_amt and credit > cap_amt:
        credit = cap_amt
        res.step("세액공제 한도", "-" + fmt_won(cap_amt), ct["basis"], "§9⑤ 단서 — {}년 공제액 상한".format(year))
    cret_tax = int(after - credit)

    # 세부담상한 150%
    prev = h.get("prev_year_total_tax")
    if prev:
        cap = int(prev * ct["burden_cap_ratio"])
        combined = prop_tax_sum + cret_tax
        if combined > cap:
            cret_tax = max(cap - prop_tax_sum, 0)
            res.step("세부담상한 적용", fmt_won(cret_tax), "종부세법 §10",
                     "직전년도 총세액상당액 {} × 150% 한도(단순 적용 — 정확 산식 별도)".format(fmt_won(prev)))
    else:
        res.warn("직전년도 총세액상당액 미입력 — 세부담상한(150%, §10) 미적용. 상한 해당 시 세액이 줄 수 있다.")

    rural = int(cret_tax * ct["rural_special_ratio"])
    res.warn("농어촌특별세(종부세의 20%)는 " + ct["rural_special_verified"])
    res.step("종부세 + 농어촌특별세", fmt_won(cret_tax + rural), ct["basis"],
             "본세 {} + 농특세 {} (12월 1~15일 납부)".format(fmt_won(cret_tax), fmt_won(rural)))

    total = prop_total + cret_tax + rural
    res.total = total
    res.step("총 보유세", fmt_won(total), None, "재산세 합계 + 종부세 + 농특세")
    res.extra = {"재산세": prop_total, "종부세": cret_tax, "농특세": rural,
                 "종부세과세표준": cret_base, "세액공제율": credit_rate}
    res.warn("재산세 주의: ①1세대1주택 공정시장가액비율 43~45%는 '2026년도 납세의무 성립분' 문언(영 §109①2호) — 매년 시행령 개정 확인 ②표준세율은 조례로 ±50% 가감 가능(§111③) ③과세표준상한제(§110③)·재산세 세부담상한(§122) 미구현 — 급등 지역은 실제 고지액이 더 낮을 수 있음.")
    return res
