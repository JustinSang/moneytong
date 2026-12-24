#!/usr/bin/env python3
"""머니통 개선 후보 검증 스크립트.

1) 계산 예시가 있는 56개 글의 숫자를 독립적으로 다시 계산해 빌드 HTML에 그대로 있는지 확인
2) 계산기 컴포넌트와 같은 공식(전기요금·대출·이자·연봉 4대보험)으로 교차 확인
3) 내부링크 대상 페이지 존재, 메타 제목·설명·FAQ·관련글 제목 고유성 확인
4) JSON-LD 파싱, 계산 예시·수정 기록·관련글 이유 블록 존재 확인
5) 보일러플레이트 문구('저장해 두세요', 공통 FAQ/관련글 제목) 제거 확인
6) 새 글(2026-year-end-tax-changes, 2027-minimum-wage, 2027-health-insurance-rate, 2027-car-tax-prepayment, 2027-january-tax-calendar, 2027-january-paystub, 2027-productive-finance-isa, 2027-youth-future-savings-3rd, 2026-year-end-tax-refund-timing, 2027-youth-irp-16-5, 2027-regional-health-insurance-january, 2027-may-comprehensive-income-tax-prep, 2027-march-tax-calendar, 2027-feb-business-status-report, 2027-midyear-leaver-year-end-tax, 2027-severance-irp-transfer, 2027-april-vat-prepayment, 2027-april-basic-pension-reform, credit-card-loss-report-guide, 2027-lunar-new-year-overseas-payment, 2027-february-bok-rate-deposit-maturity, 2027-jeonse-loan-guarantee-restriction, 2027-gen5-health-insurance-conversion, 2027-housing-pension-safetrust, 2027-housing-subscription-conversion, 2027-april-health-insurance-settlement, dcc-calculator, 2027-may-card-point-local-voucher, 2027-july-property-tax, 2027-july-vat-final-return, 2027-june-fomc-exchange-rate, 2027-july-national-pension-standard-income, 2027-august-sincerity-installment-corporate-interim, 2027-september-property-tax-second-half, 2027-october-vat-preliminary-notice, 2027-october-audit-tax-watchlist, 2027-november-year-end-tax-isa, 2027-december-13th-salary-2028-paystub, 2027-year-end-tax-changes, 2027-year-end-tax-simplified-service, 2028-february-tax-calendar, 2028-january-tax-calendar, 2028-february-finance-calendar)의 빌드 페이지·블로그 목록·홈·사이트맵 노출 확인
7) 2026-year-end-tax-changes의 7가지 제목·국민성장펀드 소득공제 섹션·핵심 수치 확인
8) rss.xml의 RSS 2.0 구조·항목 수·필수 태그·+0900 pubDate와 홈 alternate 링크 확인
9) 계산기 허브 11개(입력형 10 + 상가 계약전력 안내 1), /embed/[slug] 11개 정적 페이지의 noindex·canonical·안내 문구·sitemap 제외, 계산기 글 3곳의 임베드 코드 박스 확인
10) 2028년 1월 월급·연말정산 체크리스트 PDF의 존재·%PDF 헤더·크기, 새 글·계산기 허브·체크리스트 페이지의 PDF 링크, 홈의 PDF/RSS 링크·이메일 입력란 없음·sitemap 제외 확인
사용: python3 scripts/verify_examples.py [out_dir]   (실패 시 종료코드 1)
"""
import glob
import html
import json
import math
import os
import re
import sys
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta
from email.utils import parsedate_to_datetime
from zoneinfo import ZoneInfo

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
errors = []


def check(cond, msg):
    if not cond:
        errors.append(msg)


def won(n):
    return f"{n:,}원"


# ---------- 독립 재계산 (글에 적은 공식 그대로) ----------
def electricity(u, summer=True):
    fb, sb = (300, 450) if summer else (200, 400)
    basic = 910 if u <= fb else 1600 if u <= sb else 7300
    energy = round(min(u, fb) * 120.0 + min(max(u - fb, 0), sb - fb) * 214.6 + max(u - sb, 0) * 307.3)
    climate = round(u * 9.0)
    fuel = round(u * 5.0)
    sub = basic + energy + climate + fuel
    vat = round(sub * 0.1)
    fund = math.floor((sub * 0.027) / 10) * 10
    total = math.floor((sub + vat + fund) / 10) * 10
    return dict(basic=basic, energy=energy, climate=climate, fuel=fuel, sub=sub, vat=vat, fund=fund, total=total)


def loan_payment(P, annual, years):
    r = annual / 100 / 12
    n = years * 12
    return round(P * r * (1 + r) ** n / ((1 + r) ** n - 1))


def deposit(P, annual, months, compound=False):
    gross = round(P * ((1 + annual / 100 / 12) ** months - 1)) if compound else round(P * (annual / 100) * (months / 12))
    tax = round(gross * 0.154)
    return gross, tax, gross - tax


def isa_annual_limit(years_elapsed, cumulative):
    """조세특례제한법 제91조의29 제2항 제4호: 2,000만 원 × (1 + 경과연수, 최대 9) − 누적 납입액."""
    return 20_000_000 * (1 + min(years_elapsed, 9)) - cumulative


def youth_contribution(monthly, months, rate):
    """청년미래적금 정부기여금: 월 납입액 × 납입 개월 × 지급률(가정)."""
    return round(monthly * months * rate)


def year_end_tax_2026(gross, basic_deduction=1_500_000, standard_credit=130_000):
    """소득세법 제47조 근로소득공제, 제50조 기본공제(본인), 제59조의4 표준세액공제, 제55조 기본세율(2026년 귀속)."""
    if gross <= 5_000_000:
        ded = gross * 0.7
    elif gross <= 15_000_000:
        ded = 3_500_000 + (gross - 5_000_000) * 0.4
    elif gross <= 45_000_000:
        ded = 7_500_000 + (gross - 15_000_000) * 0.15
    elif gross <= 100_000_000:
        ded = 12_000_000 + (gross - 45_000_000) * 0.05
    else:
        ded = 14_750_000 + (gross - 100_000_000) * 0.02
    ded = min(round(ded), 20_000_000)
    income = gross - ded
    base = income - basic_deduction
    if base <= 14_000_000:
        tax = base * 0.06
    elif base <= 50_000_000:
        tax = 840_000 + (base - 14_000_000) * 0.15
    elif base <= 88_000_000:
        tax = 6_240_000 + (base - 50_000_000) * 0.24
    elif base <= 150_000_000:
        tax = 15_360_000 + (base - 88_000_000) * 0.35
    else:
        tax = 37_060_000 + (base - 150_000_000) * 0.38
    tax = round(tax)
    return dict(deduction=ded, income=income, base=base, tax=tax, credit=standard_credit, final=tax - standard_credit)


def salary_insurance(annual_man, taxfree_man=20):
    monthly = round(annual_man * 10000 / 12)
    taxable = monthly - taxfree_man * 10000
    pension = round(min(taxable, 6370000) * 0.0475)
    health = round(taxable * 0.03595)
    care = round(health * 0.1314)
    employ = round(taxable * 0.009)
    return taxable, pension, health, care, employ


def salary_insurance_2027(annual_man, taxfree_man=20):
    """2027년 1월분: 국민연금 5.0%(총 10%, 2027년 6월까지 상한 659만 원), 건강 3.595%(7.19%), 장기요양 13.90%, 고용 0.9%."""
    monthly = round(annual_man * 10000 / 12)
    taxable = monthly - taxfree_man * 10000
    pension = round(min(taxable, 6590000) * 0.05)
    health = round(taxable * 0.03595)
    care = round(health * 0.139)
    employ = round(taxable * 0.009)
    return taxable, pension, health, care, employ


def vat_prepayment(prior_tax):
    """부가가치세법 제48조 제3항: 직전 과세기간 납부세액의 50%, 1,000원 미만 단수 버림. 징수할 금액 50만 원 미만이면 고지 제외."""
    decided = math.floor(prior_tax * 0.5 / 1000) * 1000
    return decided, decided >= 500_000


def retirement_tax_2027(pay, years):
    """소득세법 제48조·제55조: 근속연수공제, 환산급여, 환산급여공제, 기본세율, 근속연수 환산, 지방소득세 10%(가정)."""
    if years <= 5:
        ded = years * 1_000_000
    elif years <= 10:
        ded = 5_000_000 + (years - 5) * 2_000_000
    elif years <= 20:
        ded = 15_000_000 + (years - 10) * 2_500_000
    else:
        ded = 40_000_000 + (years - 20) * 3_000_000
    converted = (pay - ded) * 12 // years
    if converted <= 8_000_000:
        cded = converted
    elif converted <= 70_000_000:
        cded = 8_000_000 + round((converted - 8_000_000) * 0.6)
    elif converted <= 100_000_000:
        cded = 45_200_000 + round((converted - 70_000_000) * 0.55)
    elif converted <= 300_000_000:
        cded = 61_700_000 + round((converted - 100_000_000) * 0.45)
    else:
        cded = 151_700_000 + round((converted - 300_000_000) * 0.35)
    base = converted - cded
    if base <= 14_000_000:
        annual = base * 0.06
    elif base <= 50_000_000:
        annual = base * 0.15 - 1_260_000
    elif base <= 88_000_000:
        annual = base * 0.24 - 5_760_000
    elif base <= 150_000_000:
        annual = base * 0.35 - 15_440_000
    elif base <= 300_000_000:
        annual = base * 0.38 - 19_940_000
    elif base <= 500_000_000:
        annual = base * 0.40 - 25_940_000
    elif base <= 1_000_000_000:
        annual = base * 0.42 - 35_940_000
    else:
        annual = base * 0.45 - 65_940_000
    annual = round(annual)
    tax = annual // 12 * years
    local = round(tax * 0.1)
    return dict(ded=ded, converted=converted, cded=cded, base=base, annual=annual, tax=tax, local=local, total=tax + local)


e450, e451 = electricity(450), electricity(451)
m30 = loan_payment(100_000_000, 4.0, 30)
s_taxable, s_pen, s_health, s_care, s_emp = salary_insurance(5000)
s27_taxable, s27_pen, s27_health, s27_care, s27_emp = salary_insurance_2027(5000)
s26_zero = salary_insurance(5000, 0)
s27_zero = salary_insurance_2027(5000, 0)
g_simple, t_simple, n_simple = deposit(10_000_000, 3.5, 12)
g_comp, t_comp, n_comp = deposit(10_000_000, 3.5, 12, compound=True)
isa_2028_partial = isa_annual_limit(1, 10_000_000)
isa_2028_full = isa_annual_limit(1, 20_000_000)
isa_2028_zero = isa_annual_limit(1, 0)
youth_6 = youth_contribution(500_000, 36, 0.06)
youth_15 = youth_contribution(500_000, 36, 0.15)
youth_25 = youth_contribution(500_000, 36, 0.25)
youth_12_2026 = youth_contribution(500_000, 36, 0.12)

# slug -> 빌드 HTML의 worked-example 블록에 반드시 있어야 하는 금액 문자열
EXPECT = {
    "acquisition-tax-calculator": [
        won(round(700_000_000 * 0.016667)), won(round(round(700_000_000 * 0.016667) * 0.1)),
        "0원", won(round(700_000_000 * 0.016667) + round(round(700_000_000 * 0.016667) * 0.1)),
        won(6_000_000), won(600_000), won(6_600_000), won(12_833_590 - 6_600_000),
    ],
    "basic-pension": [won(349700), won(round(349700 * 0.8)), won(round(349700 * 0.8) * 2), won(round(349700 * 0.8) * 2 - 349700)],
    "basic-pension-deduction": [won(round((2_000_000 - 1_160_000) * 0.7)), won(round((3_000_000 - 1_160_000) * 0.7)), won(700_000)],
    "2027-april-basic-pension-reform": [won(349_700), won(380_000), won(round(349_700 * 2 * 0.8)), won(round(380_000 * 2 * 0.9)), won(380_000 - 349_700)],
    "credit-card-loss-report-guide": ["2026-12-24", "2026-10-25", "2026-10-24", "2026-11-10", "60일"],
    "2027-lunar-new-year-overseas-payment": [
        "1,000,000원", "30,000원", "50,000원", "80,000원", "25,000원", "100,000원",
    ],
    "2027-february-bok-rate-deposit-maturity": [
        "300,000원", "325,000원", "350,000원", "1,625,000원", "3,250,000원", "4,875,000원",
        "103,250,000원",
    ],
    "2027-jeonse-loan-guarantee-restriction": [
        "240,000,000원", "210,000,000원", "30,000,000원", "270,000,000원",
    ],
    "2027-gen5-health-insurance-conversion": [
        "21,620원", "155,362원", "5,593,032원", "43,241원", "21,621원",
    ],
    "2027-housing-pension-safetrust": [
        "8억 2,000만 원", "5억 2,000만 원", "189만 원", "274만 원",
        "463만 원", "56만 원", "407만 원", "133만 원",
    ],
    "2027-housing-subscription-conversion": [
        "1,000만 원", "31만 원", "93만 원", "155만 원", "310만 원",
    ],
    "2027-april-health-insurance-settlement": [
        "3,000,000원", "42,000,000원", "3,500,000원", "107,850원",
        "125,825원", "17,975원", "215,700원",
    ],
    "2027-may-card-point-local-voucher": [
        "100,000P", "100,000원", "60,000P", "40,000P", "별도",
    ],
    "2027-july-property-tax": [
        "6,000,000원", "3,000,000원", "2,500,000원", "500,000원",
    ],
    "2027-september-property-tax-second-half": [
        "6,000,000원", "3,000,000원", "1,200,000원", "4,200,000원",
    ],
    "2027-october-vat-preliminary-notice": [
        "3,200,000원", "1,600,000원", "2,100,000원", "2,700,000원", "4,800,000원",
    ],
    "2027-october-audit-tax-watchlist": [
        "2026년 9월 3일", "2026년 9월 28일", "2026년 10월 6일", "2026년 10월 27일",
        "2026년 11월 30일", "2026년 12월 2일", "25일", "33일", "54일", "88일", "90일",
    ],
    "2027-november-year-end-tax-isa": [
        "99만 원", "148.5만 원", "79.2만 원", "118.8만 원", "49.5만 원",
    ],
    "2027-december-13th-salary-2028-paystub": [
        "15만 원", "15.75만 원", "20만 원", "21만 원", "25만 원", "26.25만 원", "30만 원", "31.5만 원",
    ],
    "2027-year-end-tax-changes": [
        "150만 원", "238만 원", "36만 원", "45만 원", "283만 원", "88만 원", "9만 원", "165만 원", "39.6만 원", "261.8만 원", "49.5만 원", "311.3만 원",
    ],
    "2027-year-end-tax-simplified-service": [
        "금요일", "토요일", "수요일", "54일", "55일", "420일", "2027년 1월 15일", "2028년 1월 15일", "2027년 3월 10일", "2028년 3월 10일",
    ],
    "2028-february-tax-calendar": [
        "화요일", "목요일", "금요일", "63일", "365일", "4일", "250만 원", "800만 원", "1,500만 원", "29일", "2027년 11월 30일", "2028년 2월 1일", "2028년 2월 29일",
    ],
    "2028-january-tax-calendar": [
        "토요일", "월요일", "화요일", "365일", "30일", "6일", "2일", "6개월", "2028년 1월 31일", "2028년 1월 25일", "2028년 1월 26일",
    ],
    "2028-february-finance-calendar": [
        "화요일", "목요일", "금요일", "28일", "7일", "2일", "365일", "366일", "350,000원", "53,900원", "296,100원", "2028년 2월 29일", "2028년 2월 1일",
    ],
    "car-tax-calculator": [won(400_000), won(round(400_000 * 0.85)), won(round(400_000 * 0.85 * 0.3)), won(round(400_000 * 0.85 * 1.3)), won(200_000), won(260_000), won(442_000 - 260_000)],
    "contract-power-calculator": ["30,800원/월", "61,600원/월", won(6160 * 5 * 12)],
    "electricity-bill": [
        won(e450["basic"]), won(e450["energy"]), won(e450["climate"] + e450["fuel"]), won(e450["sub"]),
        won(e450["vat"] + e450["fund"]), won(e451["basic"]), won(e451["energy"]), won(e451["sub"]),
        won(e451["vat"] + e451["fund"]), won(e450["total"]), won(e451["total"]), won(e451["total"] - e450["total"]),
    ],
    "ev-charging-calculator": [won(round(1500 / 5.0 * 295.0)), won(round(1500 / 5.0 * 325.6)), won(round(1500 / 5.0 * 393.1)),
                               won(round(1500 / 13 * 1650)), won(round(1500 / 13 * 1650) - round(1500 / 5.0 * 325.6)),
                               won(round(1500 / 5.0 * 393.1) - round(1500 / 5.0 * 295.0)),
                               won((round(1500 / 5.0 * 393.1) - round(1500 / 5.0 * 295.0)) * 12)],
    "health-insurance-dependent": ["3억 1,500만 원", "5억 8,500만 원", "연소득 1,000만 원 이하"],
    "health-insurance-refund": [won(2_000_000 - 1_120_000), won(5_000_000 - 4_460_000)],
    "interest-calculator": [won(g_simple), won(t_simple), won(n_simple), won(g_comp), won(t_comp), won(n_comp), won(n_comp - n_simple)],
    "dcc-calculator": ["700,000원", "21,000원", "35,000원", "56,000원", "735,000원"],
    "loan-calculator": [won(m30), won(m30 * 360 - 100_000_000), won(611_111), won(60_166_667), won(120_000_000),
                        won((m30 * 360 - 100_000_000) - 60_166_667)],
    "long-term-care-insurance": [won(2_512_900), won(round(2_512_900 * 0.15)), won(round(2_512_900 * 0.85)),
                                 won(round(1_528_200 * 0.15)), won(round(2_512_900 * 0.15) - round(1_528_200 * 0.15))],
    "national-pension": [won(1_000_000), won(700_000), won(1_360_000), won(660_000)],
    "property-tax-calculator": [won(264_000_000), won(408_000), won(369_600), won(81_600), won(859_200)],
    "salary-calculator": [won(s_pen), won(s_health), won(s_care), won(s_emp), won(s_pen + s_health + s_care + s_emp),
                          won(s27_pen), won(s27_care), won(s27_pen + s27_health + s27_care + s27_emp),
                          "+" + won((s27_pen + s27_health + s27_care + s27_emp) - (s_pen + s_health + s_care + s_emp)),
                          won(s27_pen - s_pen), won(s27_care - s_care),
                          won(sum(s26_zero[1:])), won(sum(s27_zero[1:])),
                          "+" + won(sum(s27_zero[1:]) - sum(s26_zero[1:])),
                          won(s27_zero[1] - s26_zero[1]), won(s27_zero[3] - s26_zero[3])],
    "severance-pay-calculator": [won(int(3_000_000 * 3 / 91.25)), won(round((3_000_000 * 3 / 91.25) * 30 * 1095 / 365)),
                                 won(round((3_000_000 * 3 / 91.25) * 30 * 1095 / 365 / 10000) * 10000)],
    "unemployment-benefits": ["66,048원/일", won(66_048 * 120), "68,100원/일", won(68_100 * 270), won(68_100 - 66_048)],
    "work-incentive": [won(1_000_000), won(500_000), "0원", won(950_000)],
    "year-end-tax": [won(round(9_000_000 * 0.165)), won(round(9_000_000 * 0.132)), won(2_000_000 - 1_485_000), won(800_000 - 515_000)],
    "2027-minimum-wage": [won(256_800), won(1_115_857), won(1_076_229), won(39_628)],
    "2027-health-insurance-rate": [
        "3,000,000원", "215,700원", "107,850원", "29,982.30원", "14,991.15원",
        "122,841원", "28,342.98원", "14,171.49원", "820원",
    ],
    "2027-car-tax-prepayment": [
        "400,000원", "120,000원", "520,000원", "334일 / 365일", "23,792원", "496,208원",
        "13,323원", "29,740원",
    ],
    "2027-january-tax-calendar": [
        "30,000,000원", "3,000,000원", "1,200,000원", "1,800,000원", "1월 25일(월)",
    ],
    "2027-january-paystub": [
        "142,500원", "150,000원", "107,850원", "14,171원", "14,991원",
        "27,000원", "291,521원", "299,841원", "8,320원",
    ],
    "2027-productive-finance-isa": [
        won(20_000_000), won(10_000_000), won(40_000_000), won(isa_2028_partial), won(200_000_000),
    ],
    "2027-youth-future-savings-3rd": [
        won(500_000), "36개월", won(18_000_000), won(youth_6), won(youth_15), won(youth_25), won(youth_12_2026),
    ],
    "2026-year-end-tax-refund-timing": [
        won(1_200_000), won(900_000), "−" + won(300_000), won(300_000) + " 환급",
        won(1_500_000), "+" + won(300_000), won(100_000) + " × 3회",
    ],
    "2027-youth-irp-16-5": [
        won(1_188_000), won(1_485_000), won(297_000), won(1_287_000), won(198_000),
        won(495_000), won(396_000), won(99_000), won(792_000),
    ],
    "2027-regional-health-insurance-january": [
        "215,700원", "42,300원", "258,000원", "35,862원", "293,862원",
        "33,901.20원", "291,901.20원", "1,960.80원", "143,800원",
    ],
    "2027-may-comprehensive-income-tax-prep": [
        "50,000,000원", "10,000,000원", "40,000,000원", "1,500,000원",
        "38,500,000원", "4,515,000원", "1,650,000원", "3,015,000원",
        "301,500원", "3,316,500원", "1,100,000원",
    ],
    "2027-march-tax-calendar": [
        "300,000,000원", "20,000,000원", "40,000,000원", "37,000,000원", "3,000,000원",
        "4,000,000원", "44,000,000원", "40,700,000원", "3,300,000원",
    ],
    "2027-feb-business-status-report": [
        "1,500,000,000원", "300,000,000원", "1,200,000,000원", "438,000,000,000원·일",
        "262,800,000,000원·일", "3.1%", "22,320,000원", "0원",
    ],
    "2027-midyear-leaver-year-end-tax": [
        "35,000,000원", "70,000,000원", "13,250,000원", "56,750,000원", "1,500,000원",
        "55,250,000원", "7,500,000원", "130,000원", "7,370,000원", "2,060,000원",
        "5,310,000원", "4,120,000원", "3,250,000원",
    ],
    "2027-severance-irp-transfer": [
        "60,000,000원", "15,000,000원", "54,000,000원", "35,600,000원", "18,400,000원",
        "1,500,000원", "1,250,000원", "125,000원", "1,375,000원", "0원",
        "58,625,000원", "962,500원", "3,000,000원", "1,000,000원", "2,000,000원",
        "24,000,000원", "17,600,000원", "6,400,000원", "384,000원", "32,000원", "35,200원",
    ],
    "2027-april-vat-prepayment": [
        "2,000,000원", "1,000,000원", "500,000원", "1,001,900원", "500,950원",
        "900,000원", "450,000원", "0원", "4,000,000원", "3,400,000원", "600,000원",
        "400,000원", "1,500,000원", "1,700,000원", "200,000원", "1,800,000원",
        "800,000원", "1,200,000원",
    ],
    "2027-july-vat-final-return": [
        "8,000,000원", "10,500,000원", "2,500,000원", "1,000,000원", "3,500,000원",
    ],
    "2027-june-fomc-exchange-rate": [
        "714.29달러", "1,421원", "703.73달러", "10.56달러", "14,784원",
        "1,410.5원", "708.97달러", "5.32달러", "7,448원",
    ],
    "2027-july-national-pension-standard-income": [
        "3,000,000원", "150,000원", "300,000원", "3,300,000원", "165,000원",
        "330,000원", "15,000원", "30,000원", "410,000원", "20,500원",
        "41,000원", "6,590,000원", "329,500원", "659,000원",
    ],
    "2027-august-sincerity-installment-corporate-interim": [
        "15,000,000원", "10,000,000원", "5,000,000원", "0원(분납 불가)", "30,000,000 −",
    ],
}

# 계산기 컴포넌트 공식과 교차 확인(글 예시가 도구 결과와 같은지)
check(e450["total"] == 85740 and e451["total"] == 92530, "전기요금 계산기 출력과 예시 불일치")
check(e451["total"] - e450["total"] == 6790, "전기요금 450→451 차이 불일치")
check(m30 == 477415, "대출 계산기 월 상환액 불일치")
check((s_pen, s_health, s_care, s_emp) == (188417, 142602, 18738, 35700), "연봉 4대보험료 계산 불일치")
check((s27_pen, s27_health, s27_care, s27_emp) == (198333, 142602, 19822, 35700),
      "2027년 연봉 4대보험료 계산 불일치")
check((s_taxable, s27_taxable) == (3966667, 3966667), "연봉 5,000만 원 과세 기준액 불일치")
check((s27_pen + s27_health + s27_care + s27_emp) - (s_pen + s_health + s_care + s_emp) == 11000,
      "비과세 20만 원 기준 2026→2027년 4대보험료 증가액(11,000원) 불일치")
check((s27_pen - s_pen, s27_care - s_care) == (9916, 1084),
      "비과세 20만 원 기준 국민연금 9,916원·장기요양 1,084원 증가액 불일치")
check((s26_zero[0], s27_zero[0]) == (4166667, 4166667), "비과세 0원 과세 기준액 불일치")
check((sum(s26_zero[1:]), sum(s27_zero[1:])) == (404892, 416446),
      "비과세 0원 기준 2026년 404,892원·2027년 416,446원 불일치")
check((s27_zero[1] - s26_zero[1], s27_zero[3] - s26_zero[3], sum(s27_zero[1:]) - sum(s26_zero[1:])) == (10416, 1138, 11554),
      "비과세 0원 기준 증가액(국민연금 10,416원·장기요양 1,138원·합계 11,554원) 불일치")
check((g_simple, t_simple, n_simple) == (350000, 53900, 296100), "예금 단리 계산 불일치")
check((isa_2028_partial, isa_2028_full, isa_2028_zero) == (30_000_000, 20_000_000, 40_000_000),
      "생산적금융 ISA 연간 한도 계산 불일치")
check((youth_6, youth_15, youth_25, youth_12_2026) == (1_080_000, 2_700_000, 4_500_000, 2_160_000),
      "청년미래적금 정부기여금 계산 불일치")
check((1_200_000 - 900_000, 1_500_000 - 1_200_000, 300_000 // 3) == (300_000, 300_000, 100_000),
      "연말정산 환급·분납 예시 계산 불일치")
check((round(9_000_000 * 0.132), round(9_000_000 * 0.165),
       round(6_000_000 * 0.132) + round(3_000_000 * 0.165), round(3_000_000 * 0.132)) ==
      (1_188_000, 1_485_000, 1_287_000, 396_000),
      "청년 IRP 16.5% 세액공제 예시 계산 불일치")
check((round(3_000_000 * 0.0719), round(200 * 211.5), round(258_000 * 0.139, 2),
       round(258_000 * 0.1314, 2), round(258_000 * 0.139 - 258_000 * 0.1314, 2),
       round(4_000_000 * 0.0719 * 0.5)) == (215_700, 42_300, 35_862.0, 33_901.2, 1_960.8, 143_800),
      "지역가입자 건강보험료·장기요양·임의계속가입 예시 계산 불일치")
check((round(38_500_000 * 0.15 - 1_260_000), round(50_000_000 * 0.033),
       round(50_000_000 * 0.022), 4_515_000 + 451_500 - 1_650_000) ==
      (4_515_000, 1_650_000, 1_100_000, 3_316_500),
      "종합소득세 과세표준·산출세액·원천징수·추가납부 예시 계산 불일치")
check((round(200_000_000 * 0.10), round(100_000_000 * 0.20), 20_000_000 + 20_000_000,
       round(200_000_000 * 0.09) + round(100_000_000 * 0.19), round(40_000_000 * 1.1),
       round(37_000_000 * 1.1), round(44_000_000 - 40_700_000)) ==
      (20_000_000, 20_000_000, 40_000_000, 37_000_000, 44_000_000, 40_700_000, 3_300_000),
      "법인세 3억 원 구간·법인지방소득세 예시 계산 불일치")
# 소득세법 제25조·시행령 제53조: (보증금 합계 − 3억 원)의 적수 × 60% × 1/365 × 이자율(3.1% 가정)
feb_deposit = 1_500_000_000
feb_base = feb_deposit - 300_000_000
feb_days = feb_base * 365
feb_sixty = feb_days * 0.6
feb_rent = round(feb_sixty / 365 * 0.031)
check((feb_base, feb_days, round(feb_sixty), feb_rent) ==
      (1_200_000_000, 438_000_000_000, 262_800_000_000, 22_320_000),
      "2주택 간주임대료(보증금 15억 원, 이자율 3.1% 가정) 예시 계산 불일치")

# 소득세법 제47조·제55조: A사 1~6월 3,500만 원 + B사 7~12월 3,500만 원(가정)의 합산 연말정산과 퇴사 시 중도 정산
ye_combined = year_end_tax_2026(70_000_000)
ye_former = year_end_tax_2026(35_000_000)
check((ye_combined["deduction"], ye_combined["income"], ye_combined["base"], ye_combined["tax"],
       ye_combined["final"], ye_former["deduction"], ye_former["base"], ye_former["tax"], ye_former["final"],
       ye_combined["final"] - ye_former["final"], ye_former["final"] * 2,
       ye_combined["final"] - ye_former["final"] * 2) ==
      (13_250_000, 56_750_000, 55_250_000, 7_500_000, 7_370_000, 10_500_000, 23_000_000, 2_190_000,
       2_060_000, 5_310_000, 4_120_000, 3_250_000),
      "중도퇴사·이직자 합산 연말정산(총급여 7,000만 원 가정) 예시 계산 불일치")

# 소득세법 제48조·제55조·시행령 제202조의2: 퇴직금 6,000만 원·근속 10년(가정)의 과세이연·연금수령 70%, 300만 원·근속 1년(가정)
rt10 = retirement_tax_2027(60_000_000, 10)
rt1 = retirement_tax_2027(3_000_000, 1)
check((rt10["ded"], rt10["converted"], rt10["cded"], rt10["base"], rt10["annual"], rt10["tax"],
       rt10["local"], rt10["total"], 60_000_000 - rt10["total"], round(rt10["total"] * 0.7),
       rt1["ded"], rt1["converted"], rt1["cded"], rt1["base"], rt1["annual"], rt1["tax"],
       rt1["local"], rt1["total"]) ==
      (15_000_000, 54_000_000, 35_600_000, 18_400_000, 1_500_000, 1_250_000,
       125_000, 1_375_000, 58_625_000, 962_500,
       1_000_000, 24_000_000, 17_600_000, 6_400_000, 384_000, 32_000,
       3_200, 35_200),
      "퇴직금 IRP 이전(6,000만 원·10년, 300만 원·1년 가정) 퇴직소득세 예시 계산 불일치")

# 부가가치세법 제48조 제3항: 예정고지 = 직전 과세기간 납부세액의 50%, 1,000원 미만 단수 버림, 징수액 50만 원 미만 고지 제외
vp_200 = vat_prepayment(2_000_000)
vp_edge = vat_prepayment(1_001_900)
vp_low = vat_prepayment(900_000)
check((vp_200, vp_edge, vp_low, 4_000_000 - 3_400_000, 1_000_000 - 600_000,
       1_500_000 - 1_700_000, 1_800_000 - 1_000_000, 1_800_000 - 600_000) ==
      ((1_000_000, True), (500_000, True), (450_000, False), 600_000, 400_000,
       -200_000, 800_000, 1_200_000),
      "4월 부가가치세 예정고지·예정신고 전환·7월 정산 예시 계산 불일치")

# 2027년 기초연금 개편 가정 예시 독립 검산(추가 감액 없음).
bp_couple_349700 = round(349_700 * 2 * 0.8)
bp_couple_380000 = round(380_000 * 2 * 0.9)
bp_monthly_gap = 380_000 - 349_700
check((bp_couple_349700, bp_couple_380000, bp_monthly_gap) == (559_520, 684_000, 30_300),
      "2027년 4월 기초연금 개편 설계 예시(349,700×2×0.8, 380,000×2×0.9, 380,000−349,700) 계산 불일치")

# 2026년 12월 24일 신고 가정 시 60일 전 날짜.
check(date(2026, 12, 24) - timedelta(days=60) == date(2026, 10, 25),
      "신용카드 분실 60일 전 날짜(2026-12-24 − 60일 = 2026-10-25) 계산 불일치")

# 2027년 설 연휴 날짜와 DCC 가정 계산.
check((date(2027, 2, 5).weekday(), date(2027, 2, 7).weekday(), date(2027, 2, 9).weekday()) ==
      (4, 6, 1),
      "2027년 설 연휴 날짜(2월 5일 금요일, 2월 7일 일요일, 2월 9일 화요일) 계산 불일치")
check((round(1_000_000 * 0.03), round(1_000_000 * 0.05), round(1_000_000 * 0.08),
       round(500_000 * 0.05), round(2_000_000 * 0.05)) ==
      (30_000, 50_000, 80_000, 25_000, 100_000),
      "DCC 3%·5%·8% 가정 계산 불일치")
# DCC 계산기: 500달러 × 1,400원 = 700,000원, 3%·5%·8% 가정과 5% 합계
check((round(500 * 1_400 * 0.03), round(500 * 1_400 * 0.05), round(500 * 1_400 * 0.08),
       700_000 + 35_000) == (21_000, 35_000, 56_000, 735_000),
      "DCC 계산기 500달러·1,400원 가정 계산 불일치")

# 2027년 2월 25일 요일과 예금 금리·예금자보호 가정 계산.
check(date(2027, 2, 25).weekday() == 3,
      "2027년 2월 25일 목요일 계산 불일치")
check((round(10_000_000 * 0.03), round(10_000_000 * 0.0325), round(10_000_000 * 0.035),
       round(50_000_000 * 0.0325), round(100_000_000 * 0.0325), round(150_000_000 * 0.0325),
       100_000_000 + round(100_000_000 * 0.0325)) ==
      (300_000, 325_000, 350_000, 1_625_000, 3_250_000, 4_875_000, 103_250_000),
      "예금 금리 3.00%·3.25%·3.50%와 예금자보호 가정 계산 불일치")

# 2027년 전세대출 보증 제한 시행일·발표일 요일과 보증비율 가정 계산.
check((date(2027, 1, 1).weekday(), date(2026, 12, 31).weekday(), date(2026, 8, 13).weekday()) ==
      (4, 3, 3),
      "전세대출 보증 제한 시행일·발표일 요일 계산 불일치")
check((round(300_000_000 * 0.8), round(300_000_000 * 0.7),
       round(300_000_000 * 0.9), round(300_000_000 * 0.1)) ==
      (240_000_000, 210_000_000, 270_000_000, 30_000_000),
      "전세대출 보증비율 80%·70%·90% 가정 계산 불일치")

# 5세대 실손보험 전환: 2026-11-23 월요일 시작, 2027-05-22 토요일 마감, 2027-05-14·21 금요일
check((date(2027, 5, 22).weekday(), date(2026, 11, 23).weekday(),
       date(2027, 5, 14).weekday(), date(2027, 5, 21).weekday()) == (5, 0, 4, 4),
      "5세대 실손 전환 기간 날짜·요일 불일치")
# 60대 여성·6개 대형 손보사 공식 예시(1세대 176,982원, 2세대 126,773원) 단순 비교
check((round(43_241 * 0.5), 176_982 - 21_620, (176_982 - 21_620) * 36,
       43_241 - 21_620, 21_620 * 36) == (21_620, 155_362, 5_593_032, 21_621, 778_320),
      "5세대 실손 1세대 가정 계산 불일치")
check((126_773 - 21_620, (126_773 - 21_620) * 36) == (105_153, 3_785_508),
      "5세대 실손 2세대 가정 계산 불일치")

# 주택연금·전월세 안심신탁: 2027-01-01 금요일 신청 시작, 2026-12-17 목요일 발표
check((date(2027, 1, 1).weekday(), date(2026, 12, 17).weekday()) == (4, 3),
      "주택연금·안심신탁 시행·발표 날짜와 요일 불일치")
# 공식 예시: 예치금 5억 2,000만 원 × 연 4.35% ÷ 12 = 월 188만 5,000원(만 원 단위 반올림 189만 원)
# 189만 원 + 274만 원 = 463만 원, 463만 원 - 56만 원 = 407만 원, 407만 원 - 274만 원 = 133만 원
check((round(520_000_000 * 0.0435 / 12),
       math.floor(520_000_000 * 0.0435 / 12 / 10_000 + 0.5),
       189 + 274, 463 - 56, 407 - 274) == (1_885_000, 189, 463, 407, 133),
      "주택연금·안심신탁 공식 예시 계산 불일치")

# 청약통장 전환: 2027-09-30 목요일 기한, 2026-09-23 수요일 보도참고
check((date(2027, 9, 30).weekday(), date(2026, 9, 23).weekday()) == (3, 2),
      "청약통장 전환 기한·보도참고 날짜와 요일 불일치")
# 3.1% 단순 이자 가정: 1,000만·3,000만·5,000만 원 연 이자, 5,000만 원 2년
check((round(10_000_000 * 0.031), round(30_000_000 * 0.031),
       round(50_000_000 * 0.031), round(50_000_000 * 0.031 * 2)) ==
      (310_000, 930_000, 1_550_000, 3_100_000),
      "청약통장 전환 3.1% 가정 계산 불일치")

# 건강보험료 정산: 2027-03-31 수요일, 2026-05-11 월요일, 2026년 요율 3.595% 가정 계산
check((date(2027, 3, 31).weekday(), date(2026, 5, 11).weekday()) == (2, 0),
      "건강보험료 정산 신고기한·2026년 분할 신청 마감 날짜와 요일 불일치")
paid_2026, recalculated_2026 = round(3_000_000 * 0.03595), round(3_500_000 * 0.03595)
monthly_diff_2026 = recalculated_2026 - paid_2026
check((paid_2026, recalculated_2026, monthly_diff_2026, monthly_diff_2026 * 12,
       round(monthly_diff_2026 * 12 / 12)) == (107_850, 125_825, 17_975, 215_700, 17_975),
      "2027년 4월 건강보험료 정산 가정 계산 불일치")
refund_monthly_2026 = paid_2026 - round(2_900_000 * 0.03595)
check((round(2_900_000 * 0.03595), refund_monthly_2026, refund_monthly_2026 * 12) ==
      (104_255, 3_595, 43_140),
      "2027년 4월 건강보험료 정산 보수 감소 가정 계산 불일치")
# 2026년 4월 정산 사례: 1,671만 명 중 1,035만 명(62%) 추가, 355만 명 환급, 281만 명 변동 없음
check((10_350_000 + 3_550_000 + 2_810_000,
       round(10_350_000 / 16_710_000 * 100),
       round(3_550_000 / 16_710_000 * 100),
       round(2_810_000 / 16_710_000 * 100)) == (16_710_000, 62, 21, 17),
      "2026년 4월 건강보험료 정산 사례 인원·비중 불일치")
# 장기요양보험료율: 2026년 0.9448% → 2027년 0.9994%, 건강보험료 대비 13.14% → 13.90%
check((round(0.9448 / 7.19 * 100, 2), round(0.9994 / 7.19 * 100, 2),
       round((0.9994 / 0.9448 - 1) * 100, 2)) == (13.14, 13.90, 5.78),
      "2027년 장기요양보험료율 인상률·건강보험료 대비 비율 불일치")

# 카드포인트 → 지역사랑상품권 전환: 60,000P + 40,000P = 100,000P, 1P=1원 가정 시 100,000원
check((60_000 + 40_000, round((60_000 + 40_000) * 1), 60_000 + 40_000 - 100_000) ==
      (100_000, 100_000, 0),
      "2027년 카드포인트 지역사랑상품권 전환 가정 계산 불일치")

# 재산세: 2027-06-01 화요일, 2027-07-16 금요일, 2027-07-31 토요일 → 2027-08-02 월요일
check((date(2027, 6, 1).weekday(), date(2027, 7, 16).weekday(),
       date(2027, 7, 31).weekday(), date(2027, 8, 2).weekday()) == (1, 4, 5, 0),
      "2027년 재산세 과세기준일·납부기한·토요일 순연 날짜와 요일 불일치")
# 지방세법 제118조·시행령 제116조 분할납부: 500만 원 이하 250만 원 초과 금액, 500만 원 초과 50% 이하
check((3_000_000 - 2_500_000, 4_000_000 - 2_500_000, 6_000_000 // 2,
       2_500_000 + 500_000 + 3_000_000) == (500_000, 1_500_000, 3_000_000, 6_000_000),
      "2027년 재산세 분할납부 가정 계산 불일치")
# 2027년 9월 재산세: 09-16 목요일, 09-30 목요일, 2024년 9월 16·30일 월요일
check((date(2027, 9, 16).weekday(), date(2027, 9, 30).weekday(),
       date(2024, 9, 16).weekday(), date(2024, 9, 30).weekday()) == (3, 3, 0, 0),
      "2027년 9월 재산세 납부기간 날짜와 요일 불일치")
# 9월 주택 2기분: 연간 600만 원의 1/2 = 300만 원, 별도 토지 120만 원 가정 시 9월 합계 420만 원
check((6_000_000 // 2, 6_000_000 // 2 + 1_200_000, 4_200_000 - 3_000_000) ==
      (3_000_000, 4_200_000, 1_200_000),
      "2027년 9월 재산세 가정 계산 불일치")

# 부가가치세 확정신고: 2027-07-25 일요일 → 07-26 월요일, 법정 환급 08-25(30일)·08-10(15일)
check((date(2027, 7, 25).weekday(), date(2027, 7, 26).weekday(),
       date(2027, 8, 25).weekday(), date(2027, 8, 10).weekday()) == (6, 0, 2, 1),
      "2027년 부가가치세 확정신고 기한·법정 환급 날짜와 요일 불일치")
check((date(2027, 7, 26) + timedelta(days=30), date(2027, 7, 26) + timedelta(days=15)) ==
      (date(2027, 8, 25), date(2027, 8, 10)),
      "2027년 부가가치세 법정 환급 30일·15일 계산 불일치")
# 2026년 1기: 07-25 토요일 → 07-27 월요일, 법정 환급 08-26·08-11, 실제 08-14·08-06
check((date(2026, 7, 25).weekday(), date(2026, 7, 27).weekday(),
       date(2026, 8, 26).weekday(), date(2026, 8, 11).weekday(),
       date(2026, 8, 14).weekday(), date(2026, 8, 6).weekday()) == (5, 0, 2, 1, 4, 3),
      "2026년 부가가치세 확정신고 기한·법정·실제 환급 날짜와 요일 불일치")
check((date(2026, 7, 27) + timedelta(days=30), date(2026, 7, 27) + timedelta(days=15)) ==
      (date(2026, 8, 26), date(2026, 8, 11)),
      "2026년 부가가치세 법정 환급 30일·15일 계산 불일치")
# 2026년 1기 신고 692만 명(개인 일반 556만 + 법인 136만), 2027년 1기 환급 가정
check((5_560_000 + 1_360_000, 8_000_000 - 10_500_000,
       2_500_000 + 1_000_000) == (6_920_000, -2_500_000, 3_500_000),
      "2026년 1기 부가가치세 신고 인원·2027년 환급 가정 계산 불일치")
# 2027년 FOMC 6월 8~9일(화·수), 6월 9일 14:00 EDT = 6월 10일 03:00 KST, 14:30 EDT = 03:30 KST
check((date(2027, 6, 8).weekday(), date(2027, 6, 9).weekday(),
       datetime(2027, 6, 9, 14, 0, tzinfo=ZoneInfo("America/New_York")).astimezone(ZoneInfo("Asia/Seoul")).isoformat(),
       datetime(2027, 6, 9, 14, 30, tzinfo=ZoneInfo("America/New_York")).astimezone(ZoneInfo("Asia/Seoul")).isoformat()) ==
      (1, 2, "2027-06-10T03:00:00+09:00", "2027-06-10T03:30:00+09:00"),
      "2027년 6월 FOMC 날짜·한국시간 변환 불일치")
# 2027년 한국은행 결정회의 8회와 6월 10일(목)·23일(수) 금융안정회의 요일
check(tuple(date(2027, m, d).weekday() for m, d in
            [(1, 14), (2, 25), (4, 9), (5, 27), (7, 15), (8, 26), (10, 15), (11, 25),
             (6, 10), (6, 23)]) == (3, 3, 4, 3, 3, 3, 4, 3, 3, 2),
      "2027년 한국은행 정기회의 날짜와 요일 불일치")
# 환전 가정: 매매기준율 1,400원, 현찰 스프레드 1.5%, 우대율 50%, 100만 원
base_usd = round(1_000_000 / 1400, 2)
cash_rate = round(1400 * 1.015)
no_pref_usd = round(1_000_000 / cash_rate, 2)
no_pref_diff = round(base_usd - no_pref_usd, 2)
pref_rate = round(1400 * 1.0075, 2)
pref_usd = round(1_000_000 / pref_rate, 2)
pref_diff = round(base_usd - pref_usd, 2)
check((base_usd, cash_rate, no_pref_usd, no_pref_diff, round(no_pref_diff * 1400),
       pref_rate, pref_usd, pref_diff, round(pref_diff * 1400)) ==
      (714.29, 1421, 703.73, 10.56, 14784, 1410.5, 708.97, 5.32, 7448),
      "2027년 6월 FOMC·환율 글 환전 비용 가정 계산 불일치")
# 2027년 7월 국민연금 기준소득월액: 2027년 요율 10%, 직장 5%+5%, 지역 10%
nps_2027 = 0.10
nps_emp = nps_2027 / 2
nps_basis = (3_000_000, 3_300_000, 410_000, 6_590_000)
check(tuple(round(b * nps_emp) for b in nps_basis) == (150_000, 165_000, 20_500, 329_500),
      "2027년 국민연금 근로자 5% 부담 계산 불일치")
check(tuple(round(b * nps_2027) for b in nps_basis) == (300_000, 330_000, 41_000, 659_000),
      "2027년 국민연금 총 10% 부담 계산 불일치")
check(round(3_300_000 * nps_emp) - round(3_000_000 * nps_emp) == 15_000,
      "2027년 국민연금 기준소득월액 300만→330만 원 증가액 불일치")
# 2027년 8월 성실신고 분납: 1,000만 원 초과 시 2개월 이내, 2,000만 원 이하는 초과분, 2,000만 원 초과는 50% 이하
# 2027-08-02 월요일, 2027-08-31 화요일, 2027-11-30 화요일, 2027-06-30 수요일, 2027-07-31 토요일
check((date(2027, 8, 2).weekday(), date(2027, 8, 31).weekday(), date(2027, 11, 30).weekday(),
       date(2027, 6, 30).weekday(), date(2027, 7, 31).weekday()) == (0, 1, 1, 2, 5),
      "2027년 8월 성실신고·법인세 일정 날짜와 요일 불일치")
check((15_000_000 - 10_000_000, 30_000_000 // 2, 10_000_000, 0) ==
      (5_000_000, 15_000_000, 10_000_000, 0),
      "2027년 8월 성실신고 분납(1,500만·3,000만·1,000만 원 가정) 계산 불일치")
check((100_000_000 // 2, 17_000_000 - 10_000_000, 30_000_000 // 2) ==
      (50_000_000, 7_000_000, 15_000_000),
      "법인세 중간예납 분납(1억·1,700만·3,000만 원 가정) 계산 불일치")
# 2027년 10월 2기 부가세: 10월 25일(월), 2028년 1월 25일(화), 2026년 10월 25일(일), 2025년 10월 25일(토)
# 2026년 예정고지 납부기한 11월 2일(월), 2025년 예정고지 납부기한 10월 31일(금), 2027년 9월 30일(목)
check((date(2027, 10, 25).weekday(), date(2028, 1, 25).weekday(), date(2026, 10, 25).weekday(),
       date(2025, 10, 25).weekday(), date(2026, 11, 2).weekday(), date(2025, 10, 31).weekday(),
       date(2027, 9, 30).weekday()) == (0, 1, 6, 5, 0, 4, 3),
      "2027년 10월 부가가치세 예정신고·확정신고·예정고지 날짜와 요일 불일치")
# 2026년 예정고지 11월 2일은 10월 31일(토)이 주말이라 월요일로 넘어간 날짜, 2025년은 10월 31일(금) 그대로
check(date(2026, 10, 31) + timedelta(days=2) == date(2026, 11, 2),
      "2026년 예정고지 납부기한 주말 연장 계산 불일치")
check((3_200_000 * 50 // 100, 2_100_000 + 2_700_000, 4_800_000 - 1_600_000,
       2_100_000 - 1_600_000) == (1_600_000, 4_800_000, 3_200_000, 500_000),
      "2027년 10월 2기 부가세 예정고지·확정신고 정산(가정) 계산 불일치")
# 2027년 10월 국정감사 세법 개정 워치리스트: 2026년 사례 날짜와 요일
# 2026-09-01 화, 09-03 목, 09-28 월, 10-06 화, 10-27 화, 11-30 월, 12-02 수, 12-21 월, 12-24 목
check((date(2026, 9, 1).weekday(), date(2026, 9, 3).weekday(), date(2026, 9, 28).weekday(),
       date(2026, 10, 6).weekday(), date(2026, 10, 27).weekday(), date(2026, 11, 30).weekday(),
       date(2026, 12, 2).weekday(), date(2026, 12, 21).weekday(), date(2026, 12, 24).weekday()) ==
      (1, 3, 0, 1, 1, 0, 2, 0, 3),
      "2026년 국정감사·본회의 사례 날짜와 요일 불일치")
audit_base = date(2026, 9, 3)
check(tuple((d - audit_base).days for d in (
    date(2026, 9, 28), date(2026, 10, 6), date(2026, 10, 27), date(2026, 11, 30), date(2026, 12, 2)
)) == (25, 33, 54, 88, 90),
      "2026년 세법개정안 제출→본회의 의결 경과일(25·33·54·88·90일) 불일치")
# 2027년 11월 연말정산 미리보기·연금저축·ISA 만기: 2026년 사례 날짜와 요일, 2027년 12월 31일 금요일
# 2026-10-28 수, 2026-12-18 금, 2027-01-14 목, 2027-01-15 금, 2027-01-19 화, 2027-03-10 수
# 2027-04-09 금, 2027-11-30 화, 2027-12-15 수, 2027-12-31 금
check((date(2026, 10, 28).weekday(), date(2026, 12, 18).weekday(), date(2027, 1, 14).weekday(),
       date(2027, 1, 15).weekday(), date(2027, 1, 19).weekday(), date(2027, 3, 10).weekday(),
       date(2027, 4, 9).weekday(), date(2027, 11, 30).weekday(), date(2027, 12, 15).weekday(),
       date(2027, 12, 31).weekday()) == (2, 4, 3, 4, 1, 2, 4, 1, 2, 4),
      "2026년 귀속 연말정산·2027년 12월 31일 날짜와 요일 불일치")
check((date(2026, 12, 18) - date(2026, 10, 28)).days == 51,
      "2026년 연말정산 미리보기 운영 기간(51일) 불일치")
# 2026년 기준 세액공제: 600만·900만 원 × 15%·12%, 지방소득세 포함 16.5%·13.2%
check(tuple(round(v * r) for v, r in ((6_000_000, 0.15), (9_000_000, 0.15), (6_000_000, 0.12), (9_000_000, 0.12))) ==
      (900_000, 1_350_000, 720_000, 1_080_000),
      "연금저축·IRP 2026년 기준 세액공제(600만·900만 원) 계산 불일치")
check(tuple(round(v * r) for v, r in ((6_000_000, 0.165), (9_000_000, 0.165), (6_000_000, 0.132), (9_000_000, 0.132))) ==
      (990_000, 1_485_000, 792_000, 1_188_000),
      "연금저축·IRP 지방소득세 포함 공제액(99만·148.5만·79.2만·118.8만 원) 계산 불일치")
check(1_485_000 - 990_000 == 495_000, "600만 원과 900만 원 공제 차이(49.5만 원) 불일치")
# ISA 의무가입기간 3년: 2024→2027, 2025→2028, 2026→2029, 2027→2030 / 전환 추가한도 10%, 300만 원 한도
check(tuple(y + 3 for y in (2024, 2025, 2026, 2027)) == (2027, 2028, 2029, 2030),
      "ISA 의무가입기간 3년 만기 연도 계산 불일치")
check((min(round(10_000_000 * 0.10), 3_000_000), min(round(30_000_000 * 0.10), 3_000_000)) == (1_000_000, 3_000_000),
      "ISA 만기 전환 추가한도(10%, 300만 원 한도) 계산 불일치")
# 2027년 12월 13월의 월급·2028년 1월 월급명세서: 기준일·결정일 요일과 국민연금 10.0%→10.5% 가정 계산
# 2027-07-14 수, 2026-08-05 수, 2027-01-15 금, 2027-03-10 수, 2027-04-09 금, 2026-09-08 화, 2027-08-05 목, 2026-12-24 목
check((date(2027, 7, 14).weekday(), date(2026, 8, 5).weekday(), date(2027, 1, 15).weekday(),
       date(2027, 3, 10).weekday(), date(2027, 4, 9).weekday(), date(2026, 9, 8).weekday(),
       date(2027, 8, 5).weekday(), date(2026, 12, 24).weekday()) == (2, 2, 4, 2, 4, 1, 3, 3),
      "2028년 최저임금·건보료율·연말정산 기준 날짜와 요일 불일치")
check(10700 * 209 == 2236300 and 10700 * 8 == 85600 and 10700 - 10320 == 380,
      "2027년 최저임금 월급(2,236,300원)·일급(85,600원)·인상액(380원) 계산 불일치")
check(round((10700 - 10320) / 10320 * 100, 1) == 3.7, "2027년 최저임금 인상률(3.7%) 계산 불일치")
check(tuple(round(v * 0.05) for v in (3_000_000, 4_000_000, 5_000_000, 6_000_000)) ==
      (150_000, 200_000, 250_000, 300_000),
      "2027년 1월 국민연금 근로자 기여금(5.0%) 가정 계산 불일치")
check(tuple(round(v * 0.0525) for v in (3_000_000, 4_000_000, 5_000_000, 6_000_000)) ==
      (157_500, 210_000, 262_500, 315_000),
      "2028년 1월 국민연금 근로자 기여금(5.25%) 가정 계산 불일치")
check(tuple(round(v * 0.0525) - round(v * 0.05) for v in (3_000_000, 4_000_000, 5_000_000, 6_000_000)) ==
      (7_500, 10_000, 12_500, 15_000),
      "국민연금 10.0%→10.5% 증가액(7,500·1만·1.25만·1.5만 원) 불일치")
check((10.5 / 2, 13.0 / 2, 2028 + 5) == (5.25, 6.5, 2033), "국민연금 근로자 기여금·2033년 13.0% 계산 불일치")
check((1_200_000 - 900_000, 1_400_000 - 1_200_000) == (300_000, 200_000),
      "13월의 월급 환급(30만 원)·추가 납부(20만 원) 가정 계산 불일치")
# 2027년 귀속 간소화 서비스: 2028년 1월 15일은 토요일, 1월 14일 금요일·1월 17일 월요일(추정일)
check((date(2028, 1, 15).weekday(), date(2028, 1, 14).weekday(), date(2028, 1, 17).weekday()) == (5, 4, 0),
      "2028년 1월 15일(토)·14일(금)·17일(월) 요일 불일치")
check((date(2027, 1, 15).weekday(), date(2028, 1, 15).weekday()) == (4, 5) and
      (date(2028, 1, 15) - date(2027, 1, 15)).days == 365,
      "2027년 1월 15일(금)에서 365일 뒤 2028년 1월 15일(토) 계산 불일치")
check(date(2027, 3, 10).weekday() == 2 and date(2028, 3, 10).weekday() == 4 and
      (date(2028, 3, 10) - date(2027, 3, 10)).days == 366,
      "2027년 3월 10일(수)→2028년 3월 10일(금) 366일 계산 불일치")
check(((date(2027, 3, 10) - date(2027, 1, 15)).days, (date(2028, 3, 10) - date(2028, 1, 15)).days,
       (date(2028, 3, 10) - date(2027, 1, 15)).days) == (54, 55, 420),
      "간소화 개통일→지급명세서 간격(54일·55일·420일) 계산 불일치")
# 2028년 2월 세금 일정: 요일·윤년·간격과 중간예납 분납 한도(국세청 중간예납 안내 사례)
check((date(2028, 2, 1).weekday(), date(2028, 2, 10).weekday(), date(2028, 2, 25).weekday(), date(2028, 2, 29).weekday()) == (1, 3, 4, 1),
      "2028년 2월 1일(화)·10일(목)·25일(금)·29일(화) 요일 불일치")
check((date(2027, 2, 1).weekday(), date(2027, 1, 31).weekday(), date(2028, 1, 31).weekday()) == (0, 6, 0),
      "2027년 2월 1일(월)·2027년 1월 31일(일)·2028년 1월 31일(월) 요일 불일치")
check(((date(2028, 2, 1) - date(2027, 2, 1)).days, (date(2028, 2, 29) - date(2027, 2, 28)).days,
       (date(2028, 2, 29) - date(2028, 2, 1)).days) == (365, 366, 28),
      "2027~2028년 2월 간격(365일·366일·28일) 계산 불일치")
check(((date(2028, 2, 1) - date(2027, 11, 30)).days, (date(2028, 2, 1) - date(2028, 1, 28)).days) == (63, 4),
      "2027년 11월 30일 중간예납→2028년 2월 1일 분납 63일·설 연휴 뒤 4일 계산 불일치")
check(((date(2028, 3, 1) - date(2028, 2, 1)).days, (date(2027, 3, 1) - date(2027, 2, 1)).days) == (29, 28),
      "2028년 윤년 2월 29일·2027년 2월 28일 계산 불일치")
check((12_500_000 - 10_000_000, 18_000_000 - 10_000_000, round(30_000_000 * 0.5)) == (2_500_000, 8_000_000, 15_000_000),
      "중간예납 분납 한도(250만·800만·1,500만 원) 계산 불일치")
# 2028년 1월 세금 달력: 요일·간격·귀속 기간 재계산.
check((date(2028, 1, 1).weekday(), date(2028, 1, 10).weekday(), date(2028, 1, 11).weekday(),
       date(2028, 1, 15).weekday(), date(2028, 1, 25).weekday(), date(2028, 1, 31).weekday()) == (5, 0, 1, 5, 1, 0),
      "2028년 1월 1일(토)·10일(월)·11일(화)·15일(토)·25일(화)·31일(월) 요일 불일치")
check((date(2027, 1, 1).weekday(), date(2027, 1, 10).weekday(), date(2027, 1, 11).weekday(),
       date(2027, 1, 25).weekday(), date(2027, 1, 31).weekday()) == (4, 6, 0, 0, 6),
      "2027년 1월 1일(금)·10일(일)·11일(월)·25일(월)·31일(일) 요일 불일치")
check(((date(2028, 1, 1) - date(2027, 1, 1)).days, (date(2028, 1, 25) - date(2027, 1, 25)).days,
       (date(2028, 1, 31) - date(2028, 1, 1)).days, (date(2028, 1, 31) - date(2028, 1, 25)).days,
       (date(2028, 1, 17) - date(2028, 1, 15)).days, (date(2028, 1, 28) - date(2028, 1, 26)).days,
       (date(2028, 2, 1) - date(2028, 1, 31)).days) == (365, 365, 30, 6, 2, 2, 1),
      "2027→2028년 1월 간격(365일·30일·6일·2일·1일) 계산 불일치")
# 2028년 2월 금융 일정: 요일·간격·예금 이자 재계산.
check((date(2028, 2, 1).weekday(), date(2028, 2, 10).weekday(), date(2028, 2, 25).weekday(),
       date(2028, 2, 29).weekday()) == (1, 3, 4, 1),
      "2028년 2월 1일(화)·10일(목)·25일(금)·29일(화) 요일 불일치")
check((date(2027, 1, 14).weekday(), date(2027, 2, 11).weekday(), date(2027, 2, 25).weekday()) == (3, 3, 3),
      "2027년 1월 14일(목)·2월 11일(목)·2월 25일(목) 요일 불일치")
check(((date(2028, 2, 29) - date(2028, 2, 1)).days, (date(2028, 2, 1) - date(2028, 1, 25)).days,
       (date(2028, 1, 28) - date(2028, 1, 26)).days, (date(2029, 2, 28) - date(2028, 2, 29)).days,
       (date(2028, 2, 1) - date(2027, 2, 1)).days, (date(2028, 2, 29) - date(2027, 2, 28)).days) == (28, 7, 2, 365, 365, 366),
      "2028년 2월 간격(28일·7일·2일·365일·366일) 계산 불일치")
check(deposit(10_000_000, 3.5, 12) == (350_000, 53_900, 296_100),
      "2028년 2월 금융 일정 예금 이자 예시(세전 350,000·세금 53,900·세후 296,100) 불일치")
# ---------- 빌드 HTML 검증 ----------
NEW_SLUGS = ("2026-year-end-tax-changes", "2027-minimum-wage", "2027-health-insurance-rate", "2027-car-tax-prepayment", "2027-january-tax-calendar", "2027-january-paystub", "2027-productive-finance-isa", "2027-youth-future-savings-3rd", "2026-year-end-tax-refund-timing", "2027-youth-irp-16-5", "2027-regional-health-insurance-january", "2027-may-comprehensive-income-tax-prep", "2027-march-tax-calendar", "2027-feb-business-status-report", "2027-midyear-leaver-year-end-tax", "2027-severance-irp-transfer", "2027-april-vat-prepayment", "2027-april-basic-pension-reform", "credit-card-loss-report-guide", "2027-lunar-new-year-overseas-payment", "2027-february-bok-rate-deposit-maturity", "2027-jeonse-loan-guarantee-restriction", "2027-gen5-health-insurance-conversion", "2027-housing-pension-safetrust", "2027-housing-subscription-conversion", "2027-april-health-insurance-settlement", "2027-may-card-point-local-voucher", "2027-july-property-tax", "2027-july-vat-final-return", "2027-june-fomc-exchange-rate", "2027-july-national-pension-standard-income", "2027-august-sincerity-installment-corporate-interim", "2027-september-property-tax-second-half", "2027-october-vat-preliminary-notice", "2027-october-audit-tax-watchlist", "2027-november-year-end-tax-isa", "2027-december-13th-salary-2028-paystub", "2027-year-end-tax-changes", "2027-year-end-tax-simplified-service", "2028-february-tax-calendar", "2028-january-tax-calendar", "2028-february-finance-calendar")
GUIDE_SLUG = "2026-year-end-tax-changes"
pages = {}
for path in sorted(glob.glob(os.path.join(OUT, "blog", "*.html"))):
    slug = os.path.basename(path)[:-5]
    raw = open(path, encoding="utf-8").read()
    pages[slug] = raw

check(len(pages) == len(EXPECT) + 1,
      f"블로그 글 페이지 수가 {len(EXPECT) + 1}개가 아님: {len(pages)}")
for new_slug in NEW_SLUGS:
    check(new_slug in pages, f"{new_slug}: 빌드 페이지 없음")

existing = set(pages)
for slug, expected in EXPECT.items():
    raw = pages.get(slug)
    if not raw:
        errors.append(f"{slug}: 빌드 페이지 없음")
        continue
    m = re.search(r'<section class="worked-example">(.*?)</section>', raw, re.S)
    if not m:
        errors.append(f"{slug}: 계산 예시 블록 없음")
        continue
    block = html.unescape(re.sub(r"<[^>]+>", " ", m.group(1)))
    block = re.sub(r"\s+", " ", block)
    for e in expected:
        if e not in block:
            errors.append(f"{slug}: 계산 예시에 {e} 없음")

# 연말정산 가이드: 7번째 변경 항목(국민성장펀드 소득공제)과 제목·설명 갱신 확인
guide_raw = pages.get(GUIDE_SLUG, "")
guide_art = re.search(r"<article[^>]*>(.*?)</article>", guide_raw, re.S)
guide_body = guide_art.group(1) if guide_art else ""
guide_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", guide_body)))
guide_title_match = re.search(r"<title>(.*?)</title>", guide_raw, re.S)
guide_title = html.unescape(guide_title_match.group(1)) if guide_title_match else ""
guide_desc_match = re.search(r'<meta name="description" content="(.*?)"', guide_raw, re.S)
guide_desc = html.unescape(guide_desc_match.group(1)) if guide_desc_match else ""
check("7가지" in guide_title, f"{GUIDE_SLUG}: 제목에 7가지 없음")
check("국민성장펀드" in guide_desc, f"{GUIDE_SLUG}: 설명 메타에 국민성장펀드 없음")
check("6가지" not in guide_title and "6가지" not in guide_desc and "6가지" not in guide_text
      and "기부분" not in guide_text,
      f"{GUIDE_SLUG}: 제목·설명·본문에 6가지 또는 기부분 표현이 남아 있음")
for token in (
    "7. 국민성장펀드 소득공제",
    "2026년 5월 12일",
    "2030년 12월 31일",
    "3년 이상",
    "3천만 원 이하",
    "40%",
    "20%",
    "10%",
    "14%",
    "1,200만 원",
    "1,600만 원",
    "1,800만 원",
    "2억 원",
    "금융소득종합과세",
    "소득공제 종합한도",
    "2,500만 원",
    "가정하면",
    "800만 원",
):
    check(token in guide_text, f"{GUIDE_SLUG}: 본문에 '{token}' 없음")

# 구조·메타·링크
# 계산 예시가 있는 45개 글에는 계산 예시·수정 기록·관련글 이유·고유 제목 검사를 적용하고,
# 연말정산 가이드에는 기본 메타·구조화 데이터·링크 검사만 적용한다.
titles, descs, faqs, rels, sums = {}, {}, {}, {}, {}
for slug, raw in pages.items():
    is_remediation = slug in EXPECT
    art = re.search(r"<article[^>]*>(.*?)</article>", raw, re.S)
    body = art.group(1) if art else ""
    if is_remediation:
        check('class="worked-example"' in body, f"{slug}: 계산 예시 블록 없음")
        check('class="post-changelog"' in body, f"{slug}: 수정 기록 없음")
        check('class="rel-card-why"' in body, f"{slug}: 관련글 이유 설명 없음")
        check("저장해 두세요" not in body, f"{slug}: '저장해 두세요' 문구 남음")
        check("자주 묻는 질문 (FAQ)" not in body, f"{slug}: 공통 FAQ 제목 남음")
        check("<h2>함께 보면 좋은 글</h2>" not in body, f"{slug}: 공통 관련글 제목 남음")
    t = re.search(r"<title>(.*?)</title>", raw, re.S)
    d = re.search(r'<meta name="description" content="(.*?)"', raw, re.S)
    titles.setdefault(html.unescape(t.group(1)) if t else "", []).append(slug)
    descs.setdefault(html.unescape(d.group(1)) if d else "", []).append(slug)
    if is_remediation:
        fh = re.search(r'<section class="faq-section">\s*<h2>([^<]*)</h2>', body) or re.search(r"<h2>([^<]*)</h2>\s*<p><strong>Q1\.", body)
        rh = re.search(r"<h2>([^<]*)</h2>\s*<div[^>]*class=\"rel-cards\"", body)
        sh = re.search(r'<div class="key-summary"><strong>([^<]*)</strong>', body)
        faqs.setdefault(fh.group(1) if fh else "", []).append(slug)
        rels.setdefault(rh.group(1) if rh else "", []).append(slug)
        if sh:
            sums.setdefault(sh.group(1), []).append(slug)
    # JSON-LD
    lds = re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
    types = []
    for j in lds:
        try:
            obj = json.loads(j)
            types.append(obj.get("@type"))
        except Exception:
            errors.append(f"{slug}: JSON-LD 파싱 실패")
    for need in ("Article", "BreadcrumbList"):
        check(need in types, f"{slug}: {need} 구조화 데이터 없음")
    # 내부링크 대상 존재
    for href in set(re.findall(r'<a\b[^>]*href="(/blog/[^"#?]+)', body)):
        target = href.rstrip("/").split("/")[-1]
        check(target in existing, f"{slug}: 내부링크 대상 페이지 없음 → {href}")
    # canonical
    check('rel="canonical"' in raw, f"{slug}: canonical 없음")

for name, d in (("제목", titles), ("설명", descs), ("FAQ 제목", faqs), ("관련글 제목", rels)):
    dup = {k: v for k, v in d.items() if len(v) > 1}
    check(not dup, f"{name} 중복: {dup}")
check(len([k for k in faqs if k]) == len(EXPECT), f"FAQ 제목이 있는 개선 페이지가 {len(EXPECT)}개가 아님: {len(faqs)}")
check(len([k for k in rels if k]) == len(EXPECT), f"관련글 제목이 있는 개선 페이지가 {len(EXPECT)}개가 아님: {len(rels)}")

# 내부링크 유입 0 페이지 없음
inbound = {s: 0 for s in EXPECT}
for slug, raw in pages.items():
    if slug not in EXPECT:
        continue
    body = re.search(r"<article[^>]*>(.*?)</article>", raw, re.S).group(1)
    for href in set(re.findall(r'<a\b[^>]*href="(/blog/[^"#?]+)', body)):
        target = href.rstrip("/").split("/")[-1]
        if target != slug and target in inbound:
            inbound[target] += 1
orphans = [s for s, n in inbound.items() if n == 0]
check(not orphans, f"내부링크 유입 0 페이지: {orphans}")

# 새 글 노출 확인: 블로그 목록·홈·사이트맵
for new_slug in NEW_SLUGS:
    for listing in ("blog.html", "index.html"):
        listing_path = os.path.join(OUT, listing)
        check(os.path.exists(listing_path) and new_slug in open(listing_path, encoding="utf-8").read(),
              f"{new_slug}: {listing}에 링크 없음")
    sitemap_path = os.path.join(OUT, "sitemap.xml")
    check(os.path.exists(sitemap_path) and f"/blog/{new_slug}<" in open(sitemap_path, encoding="utf-8").read(),
          f"{new_slug}: sitemap.xml에 없음")

# 계산기 허브(/calculators): 11개 항목(입력형 계산기 10개 + 상가 계약전력 안내 1개) 링크·참고용 안내 문구와 각 계산기 글 하단의 허브 링크 확인
CALCULATOR_SLUGS = ("salary-calculator", "severance-pay-calculator", "loan-calculator", "interest-calculator",
                    "acquisition-tax-calculator", "property-tax-calculator", "car-tax-calculator", "electricity-bill",
                    "contract-power-calculator", "ev-charging-calculator", "dcc-calculator")
hub_path = os.path.join(OUT, "calculators.html")
check(os.path.exists(hub_path), "계산기 허브 페이지(calculators.html) 없음")
if os.path.exists(hub_path):
    hub_raw = open(hub_path, encoding="utf-8").read()
    hub_text = html.unescape(hub_raw).replace("<!-- -->", "")
    check("계산 결과는 참고용이며 실제 세액·조건과 다를 수 있습니다" in hub_raw,
          "계산기 허브: 참고용 안내 문구 없음")
    check("계산기 11개" in hub_text, "계산기 허브: '계산기 11개' 문구 없음")
    check("계산기 10개" not in hub_text.replace("입력형 계산기 10개", ""), "계산기 허브: 옛 '계산기 10개' 문구가 남아 있음")
    check("입력형 계산기 10개" in hub_text and "상가 계약전력 안내 1개" in hub_text,
          "계산기 허브: 입력형 10개 + 안내 1개 구성 설명 없음")
    check("상가 계약전력 안내" in hub_text, "계산기 허브: '상가 계약전력 안내' 이름 없음")
    for calc_slug in CALCULATOR_SLUGS:
        check(f'href="/blog/{calc_slug}"' in hub_raw, f"계산기 허브: {calc_slug} 링크 없음")
        check(calc_slug in pages and 'href="/calculators"' in pages[calc_slug] and "다른 계산기" in pages[calc_slug],
              f"{calc_slug}: 계산기 허브 '다른 계산기' 링크 없음")
    check("/calculators<" in open(os.path.join(OUT, "sitemap.xml"), encoding="utf-8").read(),
          "계산기 허브: sitemap.xml에 없음")
# 계산기 임베드(/embed/[slug]): 계산기 컴포넌트가 있는 11개 슬러그만 정적 생성, noindex·원본 글 canonical·안내 문구·입력값 비전송 확인
EMBED_SLUGS = CALCULATOR_SLUGS
sitemap_raw = open(os.path.join(OUT, "sitemap.xml"), encoding="utf-8").read()
embed_ok = 0
for embed_slug in EMBED_SLUGS:
    embed_path = os.path.join(OUT, "embed", f"{embed_slug}.html")
    if not os.path.exists(embed_path):
        check(False, f"임베드 페이지 없음: embed/{embed_slug}.html")
        continue
    embed_ok += 1
    embed_raw = open(embed_path, encoding="utf-8").read()
    robots_match = re.search(r'<meta[^>]+name="robots"[^>]+content="([^"]*)"', embed_raw)
    robots_val = robots_match.group(1) if robots_match else ""
    check("noindex" in robots_val and "follow" in robots_val,
          f"embed/{embed_slug}: robots noindex, follow 메타 없음 → {robots_val!r}")
    check(f'rel="canonical" href="https://moneytong.com/blog/{embed_slug}"' in embed_raw,
          f"embed/{embed_slug}: canonical이 https://moneytong.com/blog/{embed_slug}가 아님")
    check("원본 계산기: 머니통" in embed_raw, f"embed/{embed_slug}: '원본 계산기: 머니통' 링크 없음")
    check("계산 결과는 참고용이며 실제 세액·조건과 다를 수 있습니다." in embed_raw,
          f"embed/{embed_slug}: 참고용 안내 문구 없음")
    check("입력값은 브라우저에서만 계산되며 서버로 보내지 않습니다." in embed_raw,
          f"embed/{embed_slug}: 입력값 비전송 문구 없음")
    check('type="email"' not in embed_raw and 'type="tel"' not in embed_raw,
          f"embed/{embed_slug}: 이메일·전화번호 입력란 존재")
    check(f"/embed/{embed_slug}" not in sitemap_raw, f"embed/{embed_slug}: sitemap.xml에 포함됨")
check("/embed/" not in sitemap_raw, "sitemap.xml: /embed/ URL이 포함됨")
# 계산기 글 3곳 하단 임베드 코드 박스(iframe 코드·UTM 예시·복사 버튼) 확인, 다른 글에는 없음
EMBED_CODE_SLUGS = ("salary-calculator", "severance-pay-calculator", "loan-calculator")
for code_slug in EMBED_CODE_SLUGS:
    code_raw = html.unescape(pages.get(code_slug, ""))
    check("이 계산기를 다른 곳에 붙여 넣기" in code_raw, f"{code_slug}: 임베드 코드 박스 제목 없음")
    check(f"/embed/{code_slug}?utm_source=partner&utm_medium=embed" in code_raw,
          f"{code_slug}: 임베드 iframe 코드·UTM 예시 없음")
    check("코드 복사" in code_raw, f"{code_slug}: 임베드 코드 복사 버튼 없음")
embed_code_pages = sum("이 계산기를 다른 곳에 붙여 넣기" in html.unescape(v) for v in pages.values())
check(embed_code_pages == len(EMBED_CODE_SLUGS),
      f"임베드 코드 박스가 있는 글이 {len(EMBED_CODE_SLUGS)}개가 아님: {embed_code_pages}")

# 2027년 하반기 세금·금융 체크리스트(/checklists/2027-h2): 페이지·인쇄용 CSS·허브·관련 글·사이트맵 연결 확인
checklist_path = os.path.join(OUT, "checklists", "2027-h2.html")
check(os.path.exists(checklist_path), "체크리스트 페이지(checklists/2027-h2.html) 없음")
checkbox_count = 0
if os.path.exists(checklist_path):
    checklist_raw = open(checklist_path, encoding="utf-8").read()
    checkbox_count = checklist_raw.count('type="checkbox"')
    check("2027년 하반기(8~12월) 세금·금융 체크리스트" in checklist_raw, "체크리스트: 제목 없음")
    check("지자체 고지서·국세청 안내로 최종 확인" in checklist_raw, "체크리스트: 최종 확인 문구 없음")
    for month_id in ("aug", "sep", "oct", "nov", "dec"):
        check(f'id="month-{month_id}"' in checklist_raw, f"체크리스트: month-{month_id} 섹션 없음")
    check(checkbox_count >= 15, f"체크리스트: 준비물 체크박스 부족({checkbox_count}개)")
    for linked_slug in ("2027-august-sincerity-installment-corporate-interim", "2027-september-property-tax-second-half",
                        "2027-october-vat-preliminary-notice", "2027-october-audit-tax-watchlist",
                        "2027-november-year-end-tax-isa", "2027-december-13th-salary-2028-paystub"):
        check(f'href="/blog/{linked_slug}"' in checklist_raw, f"체크리스트: {linked_slug} 링크 없음")
    check("2028년 최저임금" in checklist_raw and "미정" in checklist_raw, "체크리스트: 2028년 최저임금 미정 표시 없음")
    check("2028년 건강보험료율" in checklist_raw, "체크리스트: 2028년 건강보험료율 미정 표시 없음")
    check('href="/checklists/2027-h2-tax-checklist.pdf"' in checklist_raw, "체크리스트: PDF 링크 없음")
    checklist_pdf = os.path.join(OUT, "checklists", "2027-h2-tax-checklist.pdf")
    check(os.path.exists(checklist_pdf) and os.path.getsize(checklist_pdf) > 50000,
          "체크리스트: 정적 PDF(checklists/2027-h2-tax-checklist.pdf) 없음")
    check(os.path.exists(checklist_pdf) and open(checklist_pdf, "rb").read(5) == b"%PDF-",
          "체크리스트: PDF 파일 형식 오류")
    check("/checklists/2027-h2<" in open(os.path.join(OUT, "sitemap.xml"), encoding="utf-8").read(),
          "체크리스트: sitemap.xml에 없음")
    if os.path.exists(hub_path):
        check("계산기와 함께 보는 2027년 하반기 세금 일정" in hub_raw, "계산기 허브: 하반기 세금 일정 섹션 없음")
        check("세금 일정 체크리스트" in hub_raw, "계산기 허브: 세금 일정 체크리스트 섹션 없음")
        for month_id in ("aug", "sep", "oct", "nov", "dec"):
            check(f'href="/checklists/2027-h2#month-{month_id}"' in hub_raw,
                  f"계산기 허브: 체크리스트 month-{month_id} 링크 없음")
        check('href="/checklists/2027-h2-tax-checklist.pdf"' in hub_raw, "계산기 허브: 체크리스트 PDF 링크 없음")
    for linked_slug in ("2027-december-13th-salary-2028-paystub", "2027-november-year-end-tax-isa",
                        "2027-august-sincerity-installment-corporate-interim"):
        check(linked_slug in pages and 'href="/checklists/2027-h2"' in pages[linked_slug],
              f"{linked_slug}: 체크리스트 관련 글 링크 없음")
    print_checklist_note = True
else:
    print_checklist_note = False

# 2028년 1월 월급·연말정산 체크리스트 PDF 배포: 정적 PDF·새 글/허브/체크리스트 링크·홈 업데이트 알림·sitemap 제외 확인
PDF_2028 = "downloads/2028-january-paycheck-checklist.pdf"
pdf_2028_out = os.path.join(OUT, PDF_2028)
pdf_2028_src = os.path.join("public", PDF_2028)
for pdf_label, pdf_file in (("빌드 PDF", pdf_2028_out), ("원본 PDF", pdf_2028_src)):
    check(os.path.exists(pdf_file), f"{pdf_label} 없음: {PDF_2028}")
    if os.path.exists(pdf_file):
        check(os.path.getsize(pdf_file) > 50000, f"{pdf_label} 크기 부족: {os.path.getsize(pdf_file)} bytes")
        check(open(pdf_file, "rb").read(5) == b"%PDF-", f"{pdf_label} 파일 형식 오류(%PDF 헤더 없음)")

tax_pdf_raw = pages.get("2027-year-end-tax-changes", "")
tax_pdf_text = html.unescape(tax_pdf_raw).replace("<!-- -->", "")
check(f'href="/{PDF_2028}"' in tax_pdf_raw, "2027-year-end-tax-changes: 2028년 1월 체크리스트 PDF 링크 없음")
check(re.search(r'<a[^>]*href="/downloads/2028-january-paycheck-checklist\.pdf"[^>]*download', tax_pdf_raw),
      "2027-year-end-tax-changes: PDF 링크에 download 속성 없음")
check("2028년 1월 월급·연말정산 체크리스트 PDF 다운로드" in tax_pdf_text,
      "2027-year-end-tax-changes: PDF 다운로드 버튼 문구 없음")

if os.path.exists(hub_path):
    check(f'href="/{PDF_2028}"' in hub_raw, "계산기 허브: 2028년 1월 체크리스트 PDF 링크 없음")
    check(re.search(r'<a[^>]*href="/downloads/2028-january-paycheck-checklist\.pdf"[^>]*download', hub_raw),
          "계산기 허브: 2028년 1월 체크리스트 PDF 링크에 download 속성 없음")
    check('href="/checklists/2027-h2-tax-checklist.pdf"' in hub_raw, "계산기 허브: 기존 2027-h2 PDF 링크 없음")

if os.path.exists(checklist_path):
    check(f'href="/{PDF_2028}"' in checklist_raw, "체크리스트: 2028년 1월 체크리스트 PDF 링크 없음")
    check(re.search(r'<a[^>]*href="/downloads/2028-january-paycheck-checklist\.pdf"[^>]*download', checklist_raw),
          "체크리스트: 2028년 1월 체크리스트 PDF 링크에 download 속성 없음")
    check('href="/checklists/2027-h2-tax-checklist.pdf"' in checklist_raw, "체크리스트: 기존 2027-h2 PDF 링크 없음")

check(f"/{PDF_2028}" not in sitemap_raw and "/downloads/" not in sitemap_raw,
      "sitemap.xml: 2028년 1월 체크리스트 PDF가 포함됨")

# RSS 피드 확인
rss_path = os.path.join(OUT, "rss.xml")
check(os.path.exists(rss_path), "rss.xml 없음")
if os.path.exists(rss_path):
    try:
        rss_root = ET.parse(rss_path).getroot()
        channel = rss_root.find("channel")
        rss_items = channel.findall("item") if channel is not None else []
        check(rss_root.tag == "rss" and rss_root.attrib.get("version") == "2.0", "rss.xml: RSS 2.0 루트 아님")
        check(channel is not None, "rss.xml: channel 없음")
        check(len(rss_items) == len(pages), f"rss.xml: 항목 수 {len(rss_items)} != 블로그 페이지 {len(pages)}")
        check(len({item.findtext("link") for item in rss_items}) == len(rss_items), "rss.xml: 중복 link 있음")
        for idx, item in enumerate(rss_items, 1):
            for tag in ("title", "link", "guid", "pubDate", "description"):
                check(item.find(tag) is not None and bool((item.findtext(tag) or "").strip()),
                      f"rss.xml: {idx}번 항목 {tag} 없음")
            pub = item.findtext("pubDate") or ""
            try:
                dt = parsedate_to_datetime(pub)
                check(dt.utcoffset() is not None and int(dt.utcoffset().total_seconds()) == 9 * 3600,
                      f"rss.xml: {idx}번 항목 pubDate +0900 아님 → {pub}")
            except Exception:
                errors.append(f"rss.xml: {idx}번 항목 pubDate 형식 오류 → {pub}")
    except ET.ParseError as e:
        errors.append(f"rss.xml: XML 파싱 실패 → {e}")
index_raw = open(os.path.join(OUT, "index.html"), encoding="utf-8").read()
check('rel="alternate"' in index_raw and 'application/rss+xml' in index_raw and '/rss.xml' in index_raw,
      "index.html: RSS alternate 링크 없음")
check(re.search(r'<a[^>]*href="/downloads/2028-january-paycheck-checklist\.pdf"[^>]*download', index_raw),
      "홈: 2028년 1월 체크리스트 PDF 다운로드 링크 없음")
check(re.search(r'<a[^>]*href="/rss\.xml"', index_raw), "홈: RSS 구독 링크 없음")
check("업데이트 알림" in index_raw, "홈: '업데이트 알림' 제목 없음")
check('type="email"' not in index_raw, "홈: 이메일 입력란(type=email)이 존재함")
check("뉴스레터 구독" not in index_raw, "홈: '뉴스레터 구독' 문구가 남아 있음")
check("곧 발송" not in index_raw, "홈: '곧 발송' 약속 문구가 있음")

# ---------- 8차 초기 글 개선: 연봉 실수령액 계산기(2027년 1월분 기본·2026년 모드) ----------
salary_raw = pages.get("salary-calculator", "")
salary_art = re.search(r"<article[^>]*>(.*?)</article>", salary_raw, re.S)
salary_body = salary_art.group(1) if salary_art else ""
salary_body_nolog = re.sub(r'<details class="post-changelog">.*?</details>', "", salary_body, flags=re.S)
salary_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", salary_body_nolog)))
salary_title_m = re.search(r"<title>(.*?)</title>", salary_raw, re.S)
salary_title = html.unescape(salary_title_m.group(1)) if salary_title_m else ""
salary_desc_m = re.search(r'<meta name="description" content="(.*?)"', salary_raw, re.S)
salary_desc = html.unescape(salary_desc_m.group(1)) if salary_desc_m else ""
check("2027 연봉 실수령액 계산기" in salary_title, "salary-calculator: 제목에 '2027 연봉 실수령액 계산기' 없음")
check("2027년 1월분 국민연금 5.0%·장기요양 13.90% 기준, 2026년 모드 전환 가능" in salary_desc,
      "salary-calculator: 설명 메타에 2027년 요율·2026년 모드 문구 없음")
check("og-salary-calculator-2027.png" in salary_raw, "salary-calculator: OG 이미지가 2027용으로 바뀌지 않음")
for token in ("2027년 1월분 (기본)", "2026년", "2027년 7월", "659만 원", "404,892원", "416,446원", "11,554원", "참고용"):
    check(token in salary_text, f"salary-calculator: 본문에 '{token}' 없음")
check("2026 4대보험·세금" not in salary_text and "2026년 요율 기준" not in salary_text,
      "salary-calculator: 2026년 기준이라는 옛 문구가 남아 있음")
check("<b>" not in salary_text and "<br" not in salary_text and "&lt;b&gt;" not in salary_text,
      "salary-calculator: 본문에 태그가 글자로 노출됨")
check("이 계산기를 다른 곳에 붙여 넣기" in salary_raw, "salary-calculator: 임베드 코드 박스 없음")
embed_salary_path = os.path.join(OUT, "embed", "salary-calculator.html")
check(os.path.exists(embed_salary_path), "embed/salary-calculator.html 없음")
if os.path.exists(embed_salary_path):
    embed_salary_raw = open(embed_salary_path, encoding="utf-8").read()
    check("2027년 1월분 (기본)" in embed_salary_raw and "2026년" in embed_salary_raw,
          "embed/salary-calculator.html: 2027/2026 연도 토글 없음")

if errors:
    print(f"검증 실패 {len(errors)}건:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

print(f"검증 통과: {len(pages)}개 페이지 (계산 예시 포함 {len(EXPECT)}개 + 연말정산 가이드 1개)")
print(f"- 계산 예시 숫자 재계산 일치: {len(EXPECT)}개 글, {sum(len(v) for v in EXPECT.values())}개 금액")
print(f"- 계산기 공식 교차 확인: 전기요금 450/451kWh, 대출 1억·4%·30년, 연봉 5,000만 원 4대보험(2026년 385,457원·2027년 1월분 396,457원, 비과세 0원 404,892원→416,446원), 예금 단리, DCC 500달러·1,400원, ISA 연간 한도, 청년미래적금 기여금, 연말정산 환급·분납, 종합소득세 과세표준·추가납부, 퇴직소득세 이연, 부가가치세 예정고지, 기초연금 부부감액, 재산세 분할납부 가정")
print(f"- 연봉 실수령액 계산기: 2027년 1월분 기본·2026년 모드 토글, 2027년 7월 기준소득월액 고시 전 안내, OG 2027 이미지, 임베드 페이지 토글 확인")
print(f"- 메타 제목·설명·FAQ 제목·관련글 제목 중복 없음, FAQ/관련글 제목 {len(EXPECT)}종")
print(f"- 내부링크 대상 페이지 모두 존재, 유입 0 페이지 없음(최소 {min(inbound.values())}건)")
print(f"- 모든 페이지 Article·BreadcrumbList JSON-LD 파싱 성공, canonical 존재")
print(f"- 새 글 {', '.join(NEW_SLUGS)}: 블로그 목록·홈·sitemap.xml에 노출")
print(f"- 계산기 허브 /calculators: 계산기 {len(CALCULATOR_SLUGS)}개 링크(입력형 10 + 안내 1)·'계산기 11개' 문구·참고용 안내 문구·각 계산기 글의 '다른 계산기' 링크·sitemap.xml 확인")
print(f"- 계산기 임베드 /embed/[slug]: {embed_ok}개 정적 페이지·robots noindex/follow·canonical=/blog/{{slug}}·원본 링크·참고용/비전송 문구·이메일/전화 입력란 없음·sitemap 제외 확인")
print(f"- 임베드 코드 박스: {', '.join(EMBED_CODE_SLUGS)} 3개 글에만 iframe 코드·UTM 예시·복사 버튼 확인")
if print_checklist_note:
    print(f"- 체크리스트 /checklists/2027-h2: 8~12월 5개 월 섹션·체크박스 {checkbox_count}개·최종 확인 문구·PDF 링크·계산기 허브 일정/체크리스트 링크·관련 글 3곳·sitemap.xml 확인")
print(f"- 2028년 1월 체크리스트 PDF: {PDF_2028} ({os.path.getsize(pdf_2028_out):,} bytes, %PDF) · 새 글/계산기 허브/체크리스트 링크·홈 PDF/RSS·이메일 입력란 없음·sitemap 제외 확인")
print(f"- {GUIDE_SLUG}: 제목 7가지, 국민성장펀드 소득공제 섹션·핵심 수치 확인")
print(f"- rss.xml: RSS 2.0, {len(pages)}개 항목, 필수 태그·+0900 pubDate 확인, 홈 alternate 링크 존재")
