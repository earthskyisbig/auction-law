# 부동산 법률·세무 쟁점 위키 — 색인

law.go.kr 조문·판례(및 조세심판원 결정) 원문 근거로 미리 조사해둔 부동산 경매·세법·재개발 핵심 쟁점 모음. `statute-researcher`·
`precedent-researcher`·`tax-advisor`는 새로 조사하기 전에 **이 색인에서 관련 항목이 있는지 먼저 확인**하고, 있으면
재활용하되 조문 번호·시행일·세율은 `law_api.py`로 짧게 재검증(24h 캐시라 비용이 크지 않음)한 뒤 인용한다. 개정·판례가
자주 바뀌는 주제이므로 각 항목의 "갱신일"이 6개월(세법은 3개월) 이상 지났으면 재조사를 권장한다.

## 사용법
- 조사관: 쟁점 키워드로 이 색인을 먼저 훑는다 → 해당 항목 파일(`wiki/auction/NN-*.md`, `wiki/tax/NN-*.md`, `wiki/redev/NN-*.md`) 확인 → 근거 원문이 최신인지 조문/판례번호로 재검증 → 인용.
- 위키에 없는 쟁점이면 평소대로 law.go.kr 실조회 후, 재사용 가치가 있다고 판단되면 이 색인에 새 항목으로 추가한다(경매는 `wiki/auction/TEMPLATE.md`, 세법은 `wiki/tax/TEMPLATE.md`, 재개발·재건축은 `wiki/redev/TEMPLATE.md` 참조).
- 위키는 `_workspace/`와 달리 **git에 커밋되는 영구 자산**이다(세션 간 재사용 목적). 개별 질문의 사실관계는 넣지 않는다 — 일반화된 쟁점·기준만 담는다.

## 정책 대책 노트 (법령 검증 항목과 구별 — 발표·보도 기준 동향 추적)

| 발표일 | 대책 | 파일 | 상태 | 갱신일 |
|---|------|------|------|--------|
| 2026-08-13 | 8·13 대책 — 수도권 23만호+α 공급·금융 47.8조·이주비대출 개선·소형신축 주택수특례 연장·전세대출보증 제한 확대·토지보상법 개정 발의(조합원 지위양도 완화는 제외) | [policy/2026-0813-daechaek.md](policy/2026-0813-daechaek.md) | ⚠ 발표 기준(국토부·금융위 **안건 원문 PDF** 확인) — 입법·시행령 개정 추적 중 | 2026-09-27 |

> 정책 노트 작성 원칙: 언론 요약이 아니라 **국토부(molit.go.kr)·금융위(fsc.go.kr) 보도자료·안건 원문을 직접 확보**해 정리한다. 과제별 조치사항(법 개정/시행령/행정지도)과 시행시기를 반드시 병기한다.

## 경매 목록

| # | 쟁점 | 카테고리 | 파일 | 상태 | 갱신일 |
|---|------|---------|------|------|--------|
| 1 | 말소기준권리 판단과 인수/소멸 권리 구분 | 권리분석 기본 | [01-malso-gijunkwonli.md](auction/01-malso-gijunkwonli.md) | 완료 | 2026-07-27 |
| 2 | 유치권 성립요건과 허위·가장 유치권 판별 | 유치권 | [02-yuchikwon-seongrip.md](auction/02-yuchikwon-seongrip.md) | 완료 | 2026-07-27 |
| 3 | 법정지상권 성립요건 | 법정지상권 | [03-beopjeongjisangkwon.md](auction/03-beopjeongjisangkwon.md) | 완료 | 2026-07-27 |
| 4 | 임차인 대항력 요건과 인수 여부 | 임차인 권리 | [04-imchain-daehangryeok.md](auction/04-imchain-daehangryeok.md) | 완료 | 2026-07-27 |
| 5 | 최우선변제 소액임차인 보증금 | 임차인 권리 | [05-choewooseon-byeonje.md](auction/05-choewooseon-byeonje.md) | 완료 (연혁표 보강) | 2026-08-10 |
| 6 | 배당순위(확정일자부 임차권·전세권·근저당) | 배당 | [06-baedang-sunwi.md](auction/06-baedang-sunwi.md) | 완료 | 2026-07-27 |
| 7 | 당해세 우선원칙과 조세채권 배당순위 | 조세·공과금 | [07-danghaese-usun.md](auction/07-danghaese-usun.md) | 완료 | 2026-07-27 |
| 8 | 매각불허가 사유(민사집행법 §121·§123) | 절차·매각 | [08-maegak-bulheoga.md](auction/08-maegak-bulheoga.md) | 완료 | 2026-07-27 |
| 9 | 인도명령 대상·요건 vs 명도소송 | 절차·매각 | [09-indomyeongryeong.md](auction/09-indomyeongryeong.md) | 완료 | 2026-07-27 |
| 10 | 체납관리비(공용부분) 낙찰자 인수 여부 | 조세·공과금 | [10-chenap-gwanribi.md](auction/10-chenap-gwanribi.md) | 완료 | 2026-07-27 |
| 11 | 선순위 가압류·가처분·가등기의 인수 여부 | 권리분석 기본 | [11-seonsunwi-gaapryu-gacheobun.md](auction/11-seonsunwi-gaapryu-gacheobun.md) | 완료 | 2026-09-27 |
| 12 | 배당요구종기와 배당요구의 효력(실권 여부) | 배당 | [12-baedangyogu-jonggi.md](auction/12-baedangyogu-jonggi.md) | 완료 | 2026-07-27 |
| 13 | 상가임차인 대항력·권리금 회수기회 보호 | 임차인 권리 | [13-sangga-daehangryeok-gwonrigeum.md](auction/13-sangga-daehangryeok-gwonrigeum.md) | 완료 | 2026-07-27 |
| 14 | 재매각 절차(대금미납·보증금 처리) | 절차·매각 | [14-jaemaegak.md](auction/14-jaemaegak.md) | 완료 | 2026-07-27 |
| 15 | 무잉여 취소(잉여 가망 없는 경매의 취소) | 절차·매각 | [15-mujingyeo.md](auction/15-mujingyeo.md) | 완료 | 2026-07-27 |
| 16 | 지분경매(공유지분) 낙찰 후 공유물분할청구 | 특수물건 | [16-jibun-gyeongmae.md](auction/16-jibun-gyeongmae.md) | 완료 | 2026-07-27 |
| 17 | 농지 낙찰과 농지취득자격증명 | 특수물건 | [17-nongji-chwideukjagyeok.md](auction/17-nongji-chwideukjagyeok.md) | 완료 | 2026-07-27 |
| 18 | 선순위 전세권의 배당요구 여부에 따른 인수/소멸 | 특수물건 | [18-jeonsegwon-inswu-somyeol.md](auction/18-jeonsegwon-inswu-somyeol.md) | 완료 | 2026-07-27 |
| 19 | 조합설립인가 후 경매 취득 시 조합원 지위 승계 여부 (+**신탁방식 F절·소규모주택정비법 대비표 G절**) | 재개발·재건축 연계 | [19-johapwon-jiwi-seunggye.md](auction/19-johapwon-jiwi-seunggye.md) | 완료 (citation-verifier PASS) | 2026-08-30 |
| 20 | 투기과열지구 조합원 지위 양도 제한과 경매 예외 (+**신탁방식 재건축의 기산점** 절) | 재개발·재건축 연계 | [20-tugigwayeoljigu-johapwon-yangdo.md](auction/20-tugigwayeoljigu-johapwon-yangdo.md) | 완료 (citation-verifier PASS, 시행령 §37③ 2026.2.3 개정 반영, 8·13 대책 미변경 확인) | 2026-08-30 |
| 21 | 명도소송(인도청구소송) 절차 | 명도절차 | [21-myeongdosongsong.md](auction/21-myeongdosongsong.md) | 완료 | 2026-08-10 |
| 22 | 인도명령 6월 도과의 법적 성질과 효과 | 명도절차 | [22-indomyeongryeong-6wol-dogwa.md](auction/22-indomyeongryeong-6wol-dogwa.md) | 완료 | 2026-08-10 |
| 23 | 점유이전금지가처분 | 명도절차 | [23-jeomyuijeon-geumjigacheobun.md](auction/23-jeomyuijeon-geumjigacheobun.md) | 완료 | 2026-08-10 |
| 24 | 부동산 인도 강제집행 절차 | 명도절차 | [24-budongsan-indojipaeng.md](auction/24-budongsan-indojipaeng.md) | 완료 | 2026-08-10 |
| 25 | 유체동산(이삿짐) 처리 절차 | 명도절차 | [25-yuchedongsan-cheori.md](auction/25-yuchedongsan-cheori.md) | 완료 | 2026-08-10 |
| 26 | 상가건물 임대차보호법상 경매 시 임차권 소멸/인수 | 명도절차 | [26-sangga-imdaeeup-somyeol.md](auction/26-sangga-imdaeeup-somyeol.md) | 완료 | 2026-08-10 |
| 27 | 위반건축물과 이행강제금 (낙찰자 부담 구조·가중 제외·75% 감경·무기한 반복 + **별표15 요율표·시가표준액 산정체계·두 트랙 계산예시**) | 위반건축물 | [27-wiban-ihaenggangjegeum.md](auction/27-wiban-ihaenggangjegeum.md) | 완료 (citation-verifier PASS, **수치 전건 검증**) | 2026-12-22 |
| 28 | **특정건축물 정리에 관한 특별조치법 — 양성화** (2026.12.17 시행·18개월 한시법) | 위반건축물 | [28-teukjo-beop-yangseonghwa.md](auction/28-teukjo-beop-yangseonghwa.md) | 완료 (citation-verifier PASS) **시행 중 — 시행령 제36922호, 신고기간 2026.12.17.~2028.6.16.** · **+10절 국토부 업무처리 가이드(2026.06 초안) 운용 기준·문답 26개·가이드↔법문 충돌표** | 2026-12-22 |
| 29 | 위반건축물의 철거(행정대집행) 리스크 — 합법화 가능성이 분기점 | 위반건축물 | [29-cheolgeo-daejiphaeng.md](auction/29-cheolgeo-daejiphaeng.md) | 완료 (citation-verifier PASS, 2022두35008 반대 흐름 반영) | 2026-09-18 |
| 30 | 토지거래허가구역 실거주 의무(무주택자도 2년·임대 시 7% 이행강제금)와 **경매·공매 취득 예외**(법 §14②2호·영 §11③12·16호) — 세금·대출 조건은 예외 없음 | 절차·매각 / 규제지역 | [30-toheo-silgeoju-gyeongmae-yeoe.md](auction/30-toheo-silgeoju-gyeongmae-yeoe.md) | 완료 (조문 원문 직접 조회, 2026-12-22 갱신분 독립 검증) **10·15 토허 2027.6.30.까지 재지정 — 만료 전 재검증** | 2026-12-22 |

## 경매 3차 확장 후보 (아직 조사 안 함)
대위변제로 인한 권리관계 변동, 예고등기(폐지 전 물건 잔존 이슈), 구분소유적 공유(집합건물 대지권 미등기),
법정지상권 있는 건물의 지료 산정. — 필요 시 요청하면 같은 형식으로 추가 조사.

### 추적 필요 (기한 있음)
- **재개발 #7·#8·#9**: 2027.9.9. 시행 예정 도정법 타법개정(MST 289341)의 영향, 대법원 2022두46244 환송 후 결과, (구)광주광역시 조례의 승계 조례, 서울 조례 부칙(2018.7.19.) §29② 원문은 미확인.
- **#28 특조법**: 시행령 확정(2026-12-22 반영). 남은 것은 지자체의 상습재해·환경정비구역 지정, 면적·주차 조례, 국토부 가이드 확정본. **신고 마감 2028.6.16.**
- **#27 건물신축가격기준액 고시**: 행안부고시 제2025-82호는 **시행 2026.6.1**이며 매년 갱신된다. 연도가 바뀌면 기준액(현 주거용 860,000원/㎡)을 재확인할 것.
- **#27 시가표준액 훈령**: 행안부 훈령 제417호(시행 2026.1.1) 별표 4~7도 개정 주기가 있다.
- **#27 건축법 §22의2 사후관리 조사**(2027.2.12 시행): 대상 건축물 범위가 시행령 위임 — 시행령 공포 시 반영.
- **#30 토허 실거주·경매 예외**: 서울 전역·경기 12곳 **2027.6.30. 만료**(국토부 발표 확인, 공고문 번호 미확인). 서울시 지정 강남3구·용산 연장, 동탄·기흥·구리 별도 지정은 공고문 확인 필요. 신탁공매 허가 여부(🟡)·대출 전입 조건(⚠ 행정지도)은 미확인.
- **8·13 노트 토허 개정**(부동산거래신고법 법률 제21900호, 2026.12.9 시행): §10①2호 단서 가·나목 대통령령 기준 공포 추적.
- **세법 #22 후속(최우선)**: ① 2027년 소득세법·종부세법·조특법 **시행령**(중과 완화 대상 주택, 거주 인정 사유, 공정시장가액비율, 이주 감면 지역) ② **지방세법·지방세특례제한법** 공포(재산세 1주택 공정시장가액비율 2027년 연장 포함) → 공포 즉시 #5·#11·#22와 계산기(`auction-tax2/data/tax-rates.yaml`, `tax-calc/rules`)를 함께 고칠 것
- **조례**: 서울 외 시·군·구 조례(건축·도시계획·주차)는 이번 점검에서 확인하지 않았다. 물건별로 확인할 것.
- **원문 미확보 판례 2묶음(2026-09-27 3개월 점검)** — 결론 등재 보류: ① 세법 #16 상증령 §49① 단서 평가기간 밖 감정가액(대법원 2026.7~9월 2024두56641·2025두33867·2024두63625·2026두30892 등 15건 안팎, 국세 출처 사건명만) ② 경매 #27 세무 파급 — 무허가 증축 옥탑의 층수 산입과 1세대1주택 고가주택 판정(대법원 2026.8.21. 2026두30944 심리불속행, 수원고법 2025누981, 의정부지법 2025구단5225 — 결론 방향 미확인). 판결요지 원문 확보 후 등재.

## 세법 목록

| # | 쟁점 | 카테고리 | 파일 | 상태 | 갱신일 |
|---|------|---------|------|------|--------|
| 0 | 세율·조문 확인 로그(auction-tax2 엔진 연계 — 조문 재질문 시 API 전에 먼저 볼 것) | 공통 | [00-verification-log.md](tax/00-verification-log.md) | 운영 중 | 2026-12-22 |
| 1 | 다주택자 취득세 중과(조정대상지역·법인) | 취득세 | [01-chwideukse-jungwa.md](tax/01-chwideukse-jungwa.md) | 완료 (일시적 2주택 조정→조정 2년 정정, 영 §28의5① 2026.10.01 시행본) | 2026-11-16 |
| 2 | 주택 수 산정 기준(분양권·입주권·오피스텔) | 취득세 | [02-jutaeksu-sanjeong.md](tax/02-jutaeksu-sanjeong.md) | 완료 (8·13 소형신축 특례 연장 발표 노트 — 시행령 개정 추적 중) | 2026-09-27 |
| 3 | 생애최초 취득세 감면 요건 | 취득세 | [03-saengaechoicho-gammyeon.md](tax/03-saengaechoicho-gammyeon.md) | 완료 | 2026-09-27 |
| 4 | 경매·공매 낙찰의 취득세 과세표준·유상취득 판단 | 취득세 | [04-gyeongmae-chwideukse.md](tax/04-gyeongmae-chwideukse.md) | 완료 | 2026-08-10 |
| 5 | 종부세 1세대1주택 특례(12억 공제·세액공제) | 재산세·종부세 | [05-jongbuse-1sedae1jutaek.md](tax/05-jongbuse-1sedae1jutaek.md) | 완료 | 2026-12-22 |
| 6 | 종부세 합산배제 임대주택 요건 | 재산세·종부세 | [06-jongbuse-imdaejutaek.md](tax/06-jongbuse-imdaejutaek.md) | 완료 | 2026-12-22 |
| 7 | 부부공동명의 1주택 종부세 특례 | 재산세·종부세 | [07-bubugongdong-jongbuse.md](tax/07-bubugongdong-jongbuse.md) | 완료 | 2026-12-22 |
| 8 | 주택임대소득 과세(분리과세·등록임대 감면) | 임대소득세 | [08-jutaek-imdaesodeuk.md](tax/08-jutaek-imdaesodeuk.md) | 완료 | 2026-12-22 |
| 9 | 1세대1주택 양도세 비과세 요건(보유·거주기간, 12억) | 양도소득세 | [09-1sedae1jutaek-biguase.md](tax/09-1sedae1jutaek-biguase.md) | 완료 | 2026-12-22 |
| 10 | 일시적 2주택 비과세 특례 | 양도소득세 | [10-ilsijeok-2jutaek.md](tax/10-ilsijeok-2jutaek.md) | 완료 | 2026-12-22 |
| 11 | 다주택자 양도세 중과(조정대상지역·한시배제) | 양도소득세 | [11-yangdose-jungwa.md](tax/11-yangdose-jungwa.md) | 완료·인용검증 PASS ([검증서](tax/11-yangdose-jungwa_verification.md)) | 2026-12-22 |
| 12 | 장기보유특별공제(1세대1주택 vs 일반) | 양도소득세 | [12-janggiboyu-teukbyeolgongje.md](tax/12-janggiboyu-teukbyeolgongje.md) | 완료 | 2026-12-22 |
| 13 | 조합원 입주권 양도세 비과세·주택수 산정 | 양도소득세 | [13-ipjugwon-yangdose.md](tax/13-ipjugwon-yangdose.md) | 완료 · **상가 전환 입주권 절 추가(2026-08-13)** | 2026-12-22 |
| 14 | 분양권 양도세(단기중과·주택수 산입) | 양도소득세 | [14-bunyanggwon-yangdose.md](tax/14-bunyanggwon-yangdose.md) | 완료 | 2026-12-22 |
| 15 | 상생임대인 특례 | 양도소득세 | [15-sangsaeng-imdaein.md](tax/15-sangsaeng-imdaein.md) | 완료 | 2026-12-22 |
| 16 | 부동산 상속세 평가(시가·기준시가)와 공제 | 상속증여세 | [16-sangsokse-pyeongga.md](tax/16-sangsokse-pyeongga.md) | 완료 | 2026-08-10 |
| 17 | 부담부증여 시 양도세·증여세 병행 과세 | 상속증여세 | [17-budambu-jeungyeo.md](tax/17-budambu-jeungyeo.md) | 완료 | 2026-08-10 |
| 18 | 대체주택 양도세 비과세 특례(재건축·재개발) | 재개발재건축 특유 | [18-daechejutaek-biguase.md](tax/18-daechejutaek-biguase.md) | 완료 | 2026-12-22 |
| 19 | 청산금 과세(수령 시 양도세, 납부 시 취득가 가산) | 재개발재건축 특유 | [19-cheongsangeum-guase.md](tax/19-cheongsangeum-guase.md) | 완료 | 2026-12-22 |
| 20 | 매매사업자·법인의 부동산 양도 과세구조(비교과세·부가세) | 사업자·법인 | [20-maemaesaeopja-beobin.md](tax/20-maemaesaeopja-beobin.md) | 완료 | 2026-12-22 |
| 21 | 매매사업자 재고주택의 주택수 산정(비과세 실질판정 vs 중과 명문포함) | 사업자·법인 | [21-maemae-jaego-jutaeksu.md](tax/21-maemae-jaego-jutaeksu.md) | 완료 | 2026-12-22 |
| 22 | **2026.12 개정 총괄** — 연도별 중과·장기거주 소득공제·종부세 거주 기준·조특법·법인세 (**2027년 이후 양도·보유는 여기부터**) | 양도세·종부세 등 | [22-2026-12-gaejeong-chonggwal.md](tax/22-2026-12-gaejeong-chonggwal.md) | 완료 (2027년 시행령·지방세법 미공포 — 추적) | 2026-12-22 |

## 재개발·재건축 목록

정비사업(도정법) 도메인. **이 도메인의 핵심 특성은 법률·시행령이 정하지 않고 시·도조례와 조합 정관·관리처분계획에
위임한 사항이 많다는 것**이다 — 각 항목의 "⚠ 조례·정관 확인 필요" 절을 반드시 함께 읽을 것. 1~5번은
2026-08-13 재개발 상가 투자 종합검토 보고서를 위키화한 것이고, 7~10번은 블로그 「정비사업의 판례 길라잡이」를 단서로 판례를 찾아 원문으로 확인한 것이다.
모두 **citation-verifier 독립 검증**을 거쳤다. 판결문을 찾지 못한 하급심은 각 항목의 "조사 한계"에만 적었다.
**조례 분석은 서울특별시 기준**이므로 다른 시·도 물건은 해당 조례를 개별 확인해야 한다.

| # | 쟁점 | 카테고리 | 파일 | 상태 | 갱신일 |
|---|------|---------|------|------|--------|
| 1 | 재개발 상가 소유자의 조합원 자격(도정법 §2 9호 가목·§39①, 지위 승계 시점) | 조합원 자격 | [01-sangga-johapwon-jagyeok.md](redev/01-sangga-johapwon-jagyeok.md) | 완료 (citation-verifier PASS) | 2026-08-13 |
| 2 | **상가→아파트 분양자격** — 법률 부존재 → 시행령 §63①3 위임 → 서울조례 §36①3 권리가액 기준 | 분양자격 | [02-sangga-apt-bunyang-jagyeok.md](redev/02-sangga-apt-bunyang-jagyeok.md) | 완료 (citation-verifier PASS) | 2026-08-13 |
| 3 | 현금청산(§73) — 청산금 산정·지연이자·인도 동시이행 | 현금청산 | [03-hyeongeum-cheongsan-sangga.md](redev/03-hyeongeum-cheongsan-sangga.md) | 완료 (citation-verifier PASS) | 2026-08-13 |
| 4 | 투기과열지구 양도제한의 상가 적용(§39②, 예외 규정 사각지대, 재개발/재건축 기산점 차이) | 양도제한 | [04-tugigwayeol-sangga-yangdo.md](redev/04-tugigwayeol-sangga-yangdo.md) | 완료 (citation-verifier PASS, 시행령 §37③ 2026.2.3 개정 반영, 8·13 대책 미변경 확인) | 2026-08-30 |
| 5 | 임차인 리스크 — 보증금 구상·압류(§70②~④), 영업보상(공람공고일 기준), 권리금 배제 | 임차인·보상 | [05-sangga-imchain-bosang.md](redev/05-sangga-imchain-bosang.md) | 완료 (citation-verifier PASS) | 2026-08-13 |
| 6 | 투기과열지구 재당첨 제한(§72⑥) — 5년 분양신청 금지·공유자 연좌·상속 예외 시점·청약 재당첨 병발 | 분양자격·현금청산 | [06-tugigwayeol-jaedangcheom-jehan.md](redev/06-tugigwayeol-jaedangcheom-jehan.md) | 완료 (citation-verifier PASS) | 2026-10-01 |
| 7 | **다물권자·1세대 물건의 조합원 수와 분양권 개수** — 인가 후 여러 명이 사면 원칙적으로 1명·1주택(대법원 2020두36724), 따로 신청하면 전원 현금청산 위험 | 조합원 자격·분양자격 | [07-damulgwonja-1sedae-johapwonsu.md](redev/07-damulgwonja-1sedae-johapwonsu.md) | 완료 (citation-verifier PASS) | 2026-12-23 |
| 8 | 공유지분·합산·상속 지분의 분양자격 — 서울 구 조례(2003.12.30.)와 현행 조례 구분, 부산·광주 비교 | 분양자격 | [08-gongyu-jibun-hapsan-sangsok.md](redev/08-gongyu-jibun-hapsan-sangsok.md) | 완료 (citation-verifier PASS) | 2026-12-23 |
| 9 | 종전자산평가 기준일·관리처분 총회 통지 범위(본인 것만, 2022두46244)·1+1 분양 요건과 3년 전매 제한 | 분양자격·절차 | [09-jongjeonjasan-1plus1.md](redev/09-jongjeonjasan-1plus1.md) | 완료 (citation-verifier PASS) | 2026-12-23 |
| 10 | 분양신청 이후 — 이탈·재분양신청·인도와 보상·이전고시 전후 거래 | 현금청산·절차 | [10-bunyang-sincheong-ital-georae.md](redev/10-bunyang-sincheong-ital-georae.md) | 완료 (citation-verifier PASS) | 2026-12-23 |

세무는 별도 항목을 만들지 않고 세법 위키에 연결했다 — 상가는 취득세 주택 수에 미산입이나 **관리처분계획인가로 입주권이
되는 순간 소득세법상 주택 수에 산입**된다(조심 2020구1136). → [tax/13 "F. 상가에서 전환된 입주권"](tax/13-ipjugwon-yangdose.md)

## 재개발·재건축 확장 후보 (아직 조사 안 함)
서울 외 시·도조례(경기·인천)의 재개발 분양대상 기준, 재건축 상가→아파트 전환(시행령 §63②2호) 상세,
재건축초과이익환수제, 조합 정관 표준안의 상가 관련 조항. — 필요 시 요청하면 같은 형식으로 추가 조사.

## 세법 2차 확장 후보 (아직 조사 안 함)
농지·비사업용토지 양도세 중과, 상가·오피스텔 부가가치세(포괄양수도 면제), 재건축초과이익환수제(재건축부담금),
1세대의 범위(세대분리 요건), 해외주택 보유 시 종부세·양도세 취급. — 필요 시 요청하면 같은 형식으로 추가 조사.
