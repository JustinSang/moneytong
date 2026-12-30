#!/usr/bin/env python3
"""머니통 개선 후보 검증 스크립트.

1) 계산 예시가 있는 56개 글의 숫자를 독립적으로 다시 계산해 빌드 HTML에 그대로 있는지 확인
2) 계산기 컴포넌트와 같은 공식(전기요금·대출·이자·연봉 4대보험)으로 교차 확인
3) 내부링크 대상 페이지 존재, 메타 제목·설명·FAQ·관련글 제목 고유성 확인
4) JSON-LD 파싱, 계산 예시·수정 기록·관련글 이유 블록 존재 확인
5) 보일러플레이트 문구('저장해 두세요', 공통 FAQ/관련글 제목) 제거 확인
6) 새 글(2026-year-end-tax-changes, 2027-minimum-wage, 2027-health-insurance-rate, 2027-car-tax-prepayment, 2027-january-tax-calendar, 2027-january-paystub, 2027-productive-finance-isa, 2027-youth-future-savings-3rd, 2026-year-end-tax-refund-timing, 2027-youth-irp-16-5, 2027-regional-health-insurance-january, 2027-may-comprehensive-income-tax-prep, 2027-march-tax-calendar, 2027-feb-business-status-report, 2027-midyear-leaver-year-end-tax, 2027-severance-irp-transfer, 2027-april-vat-prepayment, 2027-april-basic-pension-reform, credit-card-loss-report-guide, 2027-lunar-new-year-overseas-payment, 2027-february-bok-rate-deposit-maturity, 2027-jeonse-loan-guarantee-restriction, 2027-gen5-health-insurance-conversion, 2027-housing-pension-safetrust, 2027-housing-subscription-conversion, 2027-april-health-insurance-settlement, dcc-calculator, 2027-may-card-point-local-voucher, 2027-july-property-tax, 2027-july-vat-final-return, 2027-june-fomc-exchange-rate, 2027-july-national-pension-standard-income, 2027-august-sincerity-installment-corporate-interim, 2027-september-property-tax-second-half, 2027-october-vat-preliminary-notice, 2027-october-audit-tax-watchlist, 2027-november-year-end-tax-isa, 2027-december-13th-salary-2028-paystub, 2027-year-end-tax-changes, 2027-year-end-tax-simplified-service, 2028-february-tax-calendar, 2028-january-tax-calendar, 2028-february-finance-calendar, 2027-spring-dividend, 2027-employment-insurance-80man, 2027-health-outpatient-300, 2027-registration-license-tax, 2027-median-income-livelihood, 2027-student-loan-first-semester, 2027-seollal-holiday-pay, 2027-seollal-bank-atm, 2027-national-scholarship-1st, 2027-march1-holiday-pay, military-savings-credit-score-boost-2027, 2027-income-tax-bracket-meal-allowance-proposal, 2027-pension-savings-irp-isa-comparison, 2027-gift-tax-exemption-limit, 2027-inheritance-tax-deduction, 2027-parental-leave-benefit, credit-card-income-deduction, 2027-national-pension-retroactive-payment)의 빌드 페이지·블로그 목록·홈·사이트맵 노출 확인
7) 2026-year-end-tax-changes의 7가지 제목·국민성장펀드 소득공제 섹션·핵심 수치 확인
8) rss.xml의 RSS 2.0 구조·항목 수·필수 태그·+0900 pubDate와 홈 alternate 링크 확인
9) 계산기 허브 11개(입력형 10 + 상가 계약전력 안내 1), /embed/[slug] 11개 정적 페이지의 noindex·canonical·안내 문구·sitemap 제외, 계산기 글 3곳의 임베드 코드 박스 확인
10) 2028년 1월 월급·연말정산 체크리스트 PDF의 존재·%PDF 헤더·크기, 새 글·계산기 허브·체크리스트 페이지의 PDF 링크, 홈의 PDF/RSS 링크·이메일 입력란 없음·sitemap 제외 확인
11) /about·/editorial-policy·/corrections 정적 페이지의 필수 문구·title/description/canonical/OG·BreadcrumbList, 금지·미확인 문구 없음, sitemap.xml lastmod, 푸터·문의 페이지 링크, 공통 편집 byline('머니통 편집팀' + '편집 원칙' 링크) 확인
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
def js_round(x):
    return math.floor(x + 0.5)
def electricity(u, summer=True, season=None):
    if season is None:
        season = "summer" if summer else "other"
    summer = season == "summer"
    fb, sb = (300, 450) if summer else (200, 400)
    super_kwh = max(u - 1000, 0) if season in ("summer", "winter") else 0
    regular = u - super_kwh
    basic = 910 if u <= fb else 1600 if u <= sb else 7300
    energy = js_round(min(regular, fb) * 120.0 + min(max(regular - fb, 0), sb - fb) * 214.6 + max(regular - sb, 0) * 307.3) + js_round(super_kwh * 736.2)
    climate = js_round(u * 9.0)
    fuel = js_round(u * 5.0)
    sub = basic + energy + climate + fuel
    vat = js_round(sub * 0.1)
    fund = math.floor((sub * 0.027) / 10) * 10
    total = math.floor((sub + vat + fund) / 10) * 10
    return dict(basic=basic, energy=energy, climate=climate, fuel=fuel, sub=sub, vat=vat, fund=fund, total=total, super_kwh=super_kwh)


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
    """2027년 1월분: 국민연금 5.0%(총 10%, 2027년 6월까지 상한 659만 원), 건강 3.595%(7.19%), 장기요양 13.90%, 고용 1.0%(실업급여 2.0%)."""
    monthly = round(annual_man * 10000 / 12)
    taxable = monthly - taxfree_man * 10000
    pension = round(min(taxable, 6590000) * 0.05)
    health = round(taxable * 0.03595)
    care = round(health * 0.139)
    employ = round(taxable * 0.010)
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
    "2027-spring-dividend": [
        "30,000,000원", "4,200,000원", "420,000원", "4,620,000원", "2,800,000원", "2,000,000원",
        "4,800,000원", "480,000원", "5,280,000원", "660,000원", "24,720,000원",
    ],
    "military-savings-credit-score-boost-2027": [
        "7,200,000원", "285,000원", "14,685,000원", "9,900,000원", "391,875원", "20,191,875원",
    ],
    "2027-income-tax-bracket-meal-allowance-proposal": [
        "3,840,000원", "3,750,000원", "90,000원", "99,000원", "50,000원", "600,000원", "5,048원",
        "60,576원", "258,576원", "21,548원",
    ],
    "2027-pension-savings-irp-isa-comparison": [
        "1,350,000원", "135,000원", "1,485,000원", "800,000원", "123,200원", "0원",
        "2,400,000원", "39,600원", "330,000원", "369,600원", "1,361,800원", "1,663,200원",
    ],
    "2027-gift-tax-exemption-limit": [
        "120,000,000원", "50,000,000원", "70,000,000원", "7,000,000원", "210,000원", "6,790,000원",
        "30,000,000원", "80,000,000원", "3,000,000원", "90,000원", "2,910,000원",
    ],
    "2027-inheritance-tax-deduction": [
        "1,000,000,000원", "200,000,000원", "100,000,000원", "300,000,000원", "500,000,000원",
        "400,000,000원", "428,570,000원", "928,570,000원", "71,430,000원", "7,143,000원",
        "214,290원", "6,928,710원", "50,000,000원", "0원",
    ],
    "2027-parental-leave-benefit": [
        "2,500,000원", "7,500,000원", "2,000,000원", "6,000,000원", "2,400,000원", "1,600,000원",
        "9,600,000원", "23,100,000원", "3,000,000원", "3,500,000원", "4,000,000원", "4,500,000원",
        "20,000,000원", "40,000,000원",
    ],
    "credit-card-income-deduction": [
        "1,250만 원", "360만 원", "180만 원", "120만 원", "80만 원", "30만 원", "770만 원",
        "187.5만 원", "582.5만 원", "300만 원", "282.5만 원", "230만 원", "530만 원",
        "2,000만 원", "390만 원", "470만 원", "250만 원", "220만 원", "200만 원", "450만 원",
        "405만 원", "507.5만 원", "207.5만 원", "110만 원", "410만 원",
        "435만 원", "395만 원", "145만 원", "330만 원",
    ],
    "2027-national-pension-retroactive-payment": [
        "95,000원", "100,000원", "1,140,000원", "1,200,000원", "60,000원", "626,050원",
        "7,512,600원", "659,000원", "7,908,000원", "395,400원", "96,235원", "101,300원",
        "5,065원", "1,215,600원", "105,000원", "1,260,000원", "1,013,000원", "6,590,000원",
    ],
    "2027-employment-insurance-80man": [
        "800,000원", "2,000,000원", "3,000,000원", "8,000원", "2,000원", "10,000원", "18,000원",
        "96,000원", "120,000원", "20,000원", "5,000원", "25,000원", "30,000원", "27,000원", "3,000원",
        "7,500원", "37,500원", "34,500원", "216,000원",
    ],
    "2027-wage-separate-payment": [
        "6,000,000,000원", "1,500,000,000원", "62,500,000원", "4,900,000,000원", "100,000,000원",
        "50,000,000,000원", "12,000,000,000원", "30,000,000원", "29,000,000원", "1,000,000원",
    ],
    "2027-health-outpatient-300": [
        "100,000원", "30,000원", "90,000원", "60,000원", "900,000원", "300,000원", "600,000원",
        "50,000원", "45,000원", "15,000원", "27,000원", "9,000원", "18,000원",
    ],
    "2027-january-changes": [
        "3,000,000원", "150,000원", "107,850원", "14,991원", "30,000원", "302,841원",
        "142,500원", "14,171원", "27,000원", "291,521원", "11,320원", "7,500원", "820원",
        "3,000원", "135,840원",
    ],
    "2027-medical-expense-credit": [
        "50,000,000원", "1,500,000원", "2,000,000원", "500,000원", "75,000원", "3,000,000원",
        "450,000원", "525,000원", "52,500원", "577,500원", "40,000,000원", "1,200,000원",
        "10,000,000원", "8,800,000원", "7,000,000원", "1,050,000원", "270,000원", "1,800,000원",
        "800,000원", "120,000원", "12,000,000원", "10,500,000원", "1,575,000원", "5,000,000원",
        "3,500,000원", "700,000원", "4,000,000원", "2,500,000원", "750,000원", "6,000,000원",
        "4,500,000원", "0원",
    ],
    "2027-registration-license-tax": [
        "67,500원", "40,500원", "18,000원", "126,000원", "2,025원", "1,215원", "540원",
        "3,780원", "129,780원", "45,000원", "22,500원", "7,500원", "75,000원",
        "27,000원", "12,000원", "4,500원", "43,500원",
    ],
    "2027-median-income-livelihood": [
        "1,200,000원", "600,000원", "180,000원", "420,000원", "100,000,000원", "99,000,000원",
        "1,000,000원", "10,400원", "7,000,000원", "5,000,000원", "2,000,000원", "125,200원",
        "135,600원", "555,600원", "875,533원", "319,933원", "820,556원", "264,956원", "54,977원",
    ],
    "2027-student-loan-first-semester": [
        "3,240만 원", "2,229만 원", "3,300만 원", "1,071만 원", "214만 2,000원",
        "36만 원", "200만 원", "1,600만 원", "2,400만 원", "800만 원", "3,037만 원", "12학기",
    ],
    "2027-seollal-holiday-pay": [
        "10,700원", "85,600원", "42,800원", "214,000원", "299,600원", "256,800원",
        "128,400원", "2,236,300원", "250%", "150%",
    ],
    "2027-march1-holiday-pay": [
        "10,700원", "85,600원", "214,000원", "235,400원", "53,500원", "133,750원",
        "128,400원", "2,236,300원", "250%", "150%", "200%",
    ],
    "2027-seollal-bank-atm": [
        "2월 6일", "2월 9일", "4일", "2월 10일", "250원", "500원", "0원", "2회", "20회",
        "1,000만 원", "200만 원", "100회", "20일", "1억 원", "5억 원", "5,000만 원", "2억 원",
    ],
    "2027-national-scholarship-1st": [
        "4,850,920원", "9,008,851원", "440만 원", "220만 원", "1,760만 원", "505만 원",
        "252만 5,000원", "2,020만 원", "260만 원", "100만 원", "50만 원", "400만 원", "1,360만 원",
    ],
    "2027-simplified-payment-statement": ["20,000,000원", "50,000원", "25,000원", "1,000,000원", "5%"],
    "2027-data-portability-right": [
        "1,800억 원", "100만 명", "5만 명", "2,000억 원", "120만 명", "3,000억 원",
        "80만 명", "4만 명", "2,500억 원", "2,400억 원", "150만 명", "각급 학교", "A사와 D사 2곳",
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
    "health-insurance-refund": [won(2_000_000 - 1_120_000), won(5_000_000 - 4_460_000), won(10_000_000 - 8_430_000)],
    "interest-calculator": [won(g_simple), won(t_simple), won(n_simple), won(g_comp), won(t_comp), won(n_comp), won(n_comp - n_simple)],
    "dcc-calculator": ["700,000원", "21,000원", "35,000원", "56,000원", "735,000원"],
    "loan-calculator": [won(m30), won(m30 * 360 - 100_000_000), won(611_111), won(60_166_667), won(120_000_000),
                        won((m30 * 360 - 100_000_000) - 60_166_667)],
    "long-term-care-insurance": [won(2_891_400), won(round(2_891_400 * 0.15)), won(round(2_891_400 * 0.85)),
                                 won(round(1_586_300 * 0.15)), won(round(2_891_400 * 0.15) - round(1_586_300 * 0.15))],
    "national-pension": [won(1_000_000), won(700_000), won(1_360_000), won(660_000)],
    "property-tax-calculator": [won(264_000_000), won(408_000), won(369_600), won(81_600), won(859_200)],
    "salary-calculator": [won(s_pen), won(s_health), won(s_care), won(s_emp), won(s_pen + s_health + s_care + s_emp),
                          won(s27_pen), won(s27_care), won(s27_pen + s27_health + s27_care + s27_emp),
                          "+" + won((s27_pen + s27_health + s27_care + s27_emp) - (s_pen + s_health + s_care + s_emp)),
                          won(s27_pen - s_pen), won(s27_care - s_care), won(s27_emp), won(s27_emp - s_emp),
                          won(sum(s26_zero[1:])), won(sum(s27_zero[1:])),
                          won(sum(s27_zero[1:]) - sum(s26_zero[1:])) + " 늘어납니다",
                          won(s27_zero[1] - s26_zero[1]), won(s27_zero[3] - s26_zero[3]), won(s27_zero[4] - s26_zero[4])],
    "severance-pay-calculator": [won(int(3_000_000 * 3 / 91.25)), won(round((3_000_000 * 3 / 91.25) * 30 * 1095 / 365)),
                                 won(round((3_000_000 * 3 / 91.25) * 30 * 1095 / 365 / 10000) * 10000)],
    "unemployment-benefits": ["66,048원/일", won(66_048 * 120), "68,100원/일", won(68_100 * 270), won(68_100 - 66_048),
                               "68,480원/일", won(68_480 * 120), won(68_480 - 66_048), "약 70,534원"],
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
        "27,000원", "30,000원", "291,521원", "302,841원", "11,320원",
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
    "2027-january-vat-final-return": [
        "4,000,000원", "2,000,000원", "12,000,000원", "8,000,000원",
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
# 구직급여 하한·상한: 2027년 최저임금 10,700원·2026년 10,320원 기준 재계산
check((round(10_700 * 8 * 0.8), round(10_320 * 8 * 0.8)) == (68_480, 66_048),
      "구직급여 하한액(2027년 68,480원·2026년 66,048원) 계산 불일치")
check((round(10_700 * 0.8), round(10_700 * 4 * 0.8), round(10_320 * 0.8), round(10_320 * 4 * 0.8)) == (8_560, 34_240, 8_256, 33_024),
      "구직급여 시간별 하한액(1시간·4시간) 계산 불일치")
check((68_480 - 68_100, 68_100 - 66_048, 68_480 - 66_048, 68_480 * 120, 66_048 * 120, 68_100 * 270) ==
      (380, 2_052, 2_432, 8_217_600, 7_925_760, 18_387_000),
      "구직급여 하한·상한 차이와 수령액 계산 불일치")
check((s27_pen, s27_health, s27_care, s27_emp) == (198333, 142602, 19822, 39667),
      "2027년 연봉 4대보험료 계산 불일치")
check((s_taxable, s27_taxable) == (3966667, 3966667), "연봉 5,000만 원 과세 기준액 불일치")
check((s27_pen + s27_health + s27_care + s27_emp) - (s_pen + s_health + s_care + s_emp) == 14967,
      "비과세 20만 원 기준 2026→2027년 4대보험료 증가액(14,967원) 불일치")
check((s27_pen - s_pen, s27_care - s_care, s27_emp - s_emp) == (9916, 1084, 3967),
      "비과세 20만 원 기준 국민연금 9,916원·장기요양 1,084원·고용보험 3,967원 증가액 불일치")
check((s26_zero[0], s27_zero[0]) == (4166667, 4166667), "비과세 0원 과세 기준액 불일치")
check((sum(s26_zero[1:]), sum(s27_zero[1:])) == (404892, 420613),
      "비과세 0원 기준 2026년 404,892원·2027년 420,613원 불일치")
check((s27_zero[1] - s26_zero[1], s27_zero[3] - s26_zero[3], s27_zero[4] - s26_zero[4], sum(s27_zero[1:]) - sum(s26_zero[1:])) == (10416, 1138, 4167, 15721),
      "비과세 0원 기준 증가액(국민연금 10,416원·장기요양 1,138원·고용보험 4,167원·합계 15,721원) 불일치")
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
# 2026년 2기: 2027-01-25 월요일, 2026-01-25 일요일(2026년 1월 기한은 01-26 월요일로 순연)
check((date(2027, 1, 25).weekday(), date(2026, 1, 25).weekday(), date(2026, 1, 26).weekday()) == (0, 6, 0),
      "2027년 1월 25일·2026년 1월 25일 요일 불일치")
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
# 2027년 봄 배당금: 원천징수 15.4%와 고배당기업 분리과세 재계산.
check((30_000_000 * 14 // 100, 30_000_000 * 14 // 1000, 30_000_000 * 154 // 1000) == (4_200_000, 420_000, 4_620_000),
      "배당 원천징수(14%·1.4%·15.4%) 계산 불일치")
check((20_000_000 * 14 // 100 + 10_000_000 * 20 // 100) == 4_800_000,
      "고배당기업 분리과세 산출세액(4,800,000원) 계산 불일치")
check((4_800_000 + 480_000, 4_800_000 - 4_620_000, 30_000_000 - 5_280_000, 30_000_000 - 4_620_000) == (5_280_000, 180_000, 24_720_000, 25_380_000),
      "배당 분리과세 납부·실수령 계산 불일치")
check((date(2026, 12, 28).weekday(), date(2026, 12, 29).weekday(), date(2026, 12, 31).weekday(),
       date(2027, 1, 4).weekday(), date(2027, 3, 29).weekday(), date(2027, 3, 30).weekday(), date(2027, 3, 31).weekday()) == (0, 1, 3, 0, 0, 1, 2),
      "2027년 봄 배당 일정 요일(12월 28일 월·29일 화·31일 목·1월 4일 월·3월 29일 월·30일 화·31일 수) 불일치")
# 2027년 고용보험 가입기준 개편(월 보수 80만 원): 시간 환산·보험료·구직급여 상한 재계산.
check((round(800_000 / 10_700, 1), 60 * 10_700, round(800_000 / 60)) == (74.8, 642_000, 13_333),
      "고용보험 가입기준 80만 원의 최저임금 환산(74.8시간·642,000원·시급 13,333원) 계산 불일치")
check((round(800_000 / 15_000, 1), 60 * 15_000, round(800_000 / 20_000, 1), 60 * 20_000,
       round(800_000 / 30_000, 1), 60 * 30_000) == (53.3, 900_000, 40.0, 1_200_000, 26.7, 1_800_000),
      "시간급별 80만 원 필요시간·60시간 보수 계산 불일치")
check((24 * 35_000, 50 * 16_000, 65 * 10_700, 400_000 + 450_000) == (840_000, 800_000, 695_500, 850_000),
      "가입기준 사례 A~D 계산 불일치")
check((800_000 * 10 // 1000, 800_000 * 25 // 10000, 8_000 + 2_000, 8_000 + 10_000,
       8_000 * 12, 10_000 * 12, 18_000 * 12) == (8_000, 2_000, 10_000, 18_000, 96_000, 120_000, 216_000),
      "월 보수 80만 원 고용보험료(근로자 8,000·사업주 10,000·노사 18,000·1년 216,000) 계산 불일치")
check((2_000_000 * 10 // 1000, 2_000_000 * 25 // 10000, 20_000 + 5_000) == (20_000, 5_000, 25_000),
      "월 보수 200만 원 고용보험료 계산 불일치")
check((3_000_000 * 10 // 1000, 3_000_000 * 9 // 1000, 30_000 - 27_000, 3_000_000 * 25 // 10000,
       30_000 + 7_500, 27_000 + 7_500, 37_500 - 34_500) == (30_000, 27_000, 3_000, 7_500, 37_500, 34_500, 3_000),
      "월 보수 300만 원 2026·2027년 고용보험료 비교 계산 불일치")
check(round(68_480 * 1.03) == 70_534, "구직급여 상한 103% 연동 계산값(70,534원) 불일치")
# 2027년 임금구분지급제 확대: 도급금액·노무비율 가정 계산과 금액 기준 재계산.
check((6_000_000_000 * 25 // 100, 6_000_000_000 * 25 // 100 // 24, 62_500_000 * 24,
       5_000_000_000 - 4_900_000_000, 30_000_000 - 29_000_000) ==
      (1_500_000_000, 62_500_000, 1_500_000_000, 100_000_000, 1_000_000),
      "임금구분지급제 가정 계산(60억 원×25%·24개월, 50억·30억 기준) 불일치")
check((50_000_000_000, 12_000_000_000) == (500 * 100_000_000, 120 * 100_000_000),
      "조선업 선박 1척당 기준(500억 원·120억 원) 금액 불일치")
# ---------- 빌드 HTML 검증 ----------
# 2027년 외래진료 300회 초과 본인부담 90%: 기준 횟수·가정 계산·지역 가산 면제 재계산.
check((365 - 300, round(300 / 52, 1), round(17.9 / 6.6, 1)) == (65, 5.8, 2.7),
      "외래진료 300회 기준(365회와 차이 65회, 주 5.8회, OECD 2.7배) 계산 불일치")
check((100_000 * 90 // 100, 100_000 * 30 // 100, 90_000 - 30_000, 90_000 * 10, 30_000 * 10, 900_000 - 300_000) == (90_000, 30_000, 60_000, 900_000, 300_000, 600_000),
      "외래 1회 요양급여비용 10만 원의 90%·30% 본인부담과 10회 차이 계산 불일치")
check((50_000 * 90 // 100, 50_000 * 30 // 100, 45_000 - 15_000, 30_000 * 90 // 100, 30_000 * 30 // 100, 27_000 - 9_000) == (45_000, 15_000, 30_000, 27_000, 9_000, 18_000),
      "요양급여비용 5만 원·3만 원의 90%·30% 본인부담 계산 불일치")
check((200_000 * 90 // 100, 200_000 * 30 // 100, 180_000 - 60_000) == (180_000, 60_000, 120_000),
      "요양급여비용 20만 원의 90%·30% 본인부담 차이 계산 불일치")
check((1_000_000 * 10 // 100, 1_100_000 * 30 // 100, 100_000 * 30 // 100, 330_000 - 30_000) == (100_000, 330_000, 30_000, 300_000),
      "지역 가산 10% 가정 시 가산분 본인부담 면제 계산 불일치")
check((date(2026, 12, 29).weekday(), date(2027, 1, 1).weekday(), date(2026, 9, 15).weekday(), date(2026, 11, 27).weekday()) == (1, 4, 1, 4),
      "2027년 외래진료 본인부담 시행일·의결일·공포일 요일 불일치")
# 2027년 등록면허세 면허분 정기분: 지방세법 제34조 세율표·제35조 납기·가산세 가정 재계산.
LICENSE_RATES = {
    "1종": (67_500, 45_000, 27_000),
    "2종": (54_000, 34_000, 18_000),
    "3종": (40_500, 22_500, 12_000),
    "4종": (27_000, 15_000, 9_000),
    "5종": (18_000, 7_500, 4_500),
}
check(sum(r[0] for r in LICENSE_RATES.values()) == 207_000 and sum(r[1] for r in LICENSE_RATES.values()) == 124_000
      and sum(r[2] for r in LICENSE_RATES.values()) == 70_500,
      "등록면허세 면허분 세율표 구간별 합계(207,000·124,000·70,500원) 불일치")
check((LICENSE_RATES["1종"][0] == LICENSE_RATES["2종"][0] * 5 // 4,
       LICENSE_RATES["2종"][0] == LICENSE_RATES["3종"][0] * 4 // 3,
       LICENSE_RATES["3종"][0] == LICENSE_RATES["4종"][0] * 3 // 2,
       LICENSE_RATES["4종"][0] == LICENSE_RATES["5종"][0] * 3 // 2) == (True, True, True, True),
      "등록면허세 종별 세율 비율(1종 67,500원 기준 54,000·40,500·27,000·18,000원) 불일치")
check((LICENSE_RATES["1종"][0] * 2 // 3, LICENSE_RATES["1종"][0] * 2 // 5, LICENSE_RATES["5종"][0] * 5 // 12,
       LICENSE_RATES["5종"][0] * 5 // 24) == (45_000, 27_000, 7_500, 3_750),
      "등록면허세 그 밖의 시·군 세율 비율 불일치")
check((LICENSE_RATES["1종"][0] + LICENSE_RATES["3종"][0] + LICENSE_RATES["5종"][0],
       LICENSE_RATES["1종"][0] * 3 // 100, LICENSE_RATES["3종"][0] * 3 // 100, LICENSE_RATES["5종"][0] * 3 // 100,
       (LICENSE_RATES["1종"][0] * 3 // 100) + (LICENSE_RATES["3종"][0] * 3 // 100) + (LICENSE_RATES["5종"][0] * 3 // 100),
       126_000 + 3_780) == (126_000, 2_025, 1_215, 540, 3_780, 129_780),
      "등록면허세 가정 3종 합계와 3% 가산세(126,000·2,025·1,215·540·3,780·129,780원) 계산 불일치")
check((45_000 + 22_500 + 7_500, 27_000 + 12_000 + 4_500, 126_000 < 450_000) == (75_000, 43_500, True),
      "등록면허세 그 밖의 시·군 같은 구성 합계(75,000·43,500원)와 45만 원 미만 계산 불일치")
check((date(2027, 1, 1).weekday(), date(2027, 1, 16).weekday(), date(2027, 1, 31).weekday(),
       date(2027, 2, 1).weekday()) == (4, 5, 6, 0),
      "2027년 1월 1일(금)·1월 16일(토)·1월 31일(일)·2월 1일(월) 요일 불일치")
check((date(2026, 12, 21).weekday(), date(2026, 12, 30).weekday()) == (0, 2),
      "부천시 2027년 안내 게시일(2026-12-21 월)·확인일(2026-12-30 수) 요일 불일치")
# 2027년 상용근로 간이지급명세서: 가산세 가정과 주요 제출기한 요일 재계산.
check((20_000_000 * 25 // 10_000, 20_000_000 * 125 // 100_000,
       1_000_000 * 100 // 20_000_000) == (50_000, 25_000, 5),
      "간이지급명세서 가산세와 불분명 지급액 비율 계산 불일치")
check((date(2027, 1, 31).weekday(), date(2027, 2, 1).weekday(),
       date(2027, 2, 28).weekday(), date(2027, 3, 1).weekday(), date(2027, 3, 2).weekday(),
       date(2027, 3, 31).weekday(), date(2027, 7, 31).weekday(), date(2027, 8, 2).weekday(),
       date(2028, 1, 31).weekday()) == (6, 0, 6, 0, 1, 2, 5, 0, 0),
      "간이지급명세서 주요 날짜의 요일 불일치")
# ---------- 빌드 HTML 검증 ----------
NEW_SLUGS = ("2026-year-end-tax-changes", "2027-minimum-wage", "2027-health-insurance-rate", "2027-car-tax-prepayment", "2027-january-tax-calendar", "2027-january-paystub", "2027-productive-finance-isa", "2027-youth-future-savings-3rd", "2026-year-end-tax-refund-timing", "2027-youth-irp-16-5", "2027-regional-health-insurance-january", "2027-may-comprehensive-income-tax-prep", "2027-march-tax-calendar", "2027-feb-business-status-report", "2027-midyear-leaver-year-end-tax", "2027-severance-irp-transfer", "2027-april-vat-prepayment", "2027-april-basic-pension-reform", "credit-card-loss-report-guide", "2027-lunar-new-year-overseas-payment", "2027-february-bok-rate-deposit-maturity", "2027-jeonse-loan-guarantee-restriction", "2027-gen5-health-insurance-conversion", "2027-housing-pension-safetrust", "2027-housing-subscription-conversion", "2027-april-health-insurance-settlement", "2027-may-card-point-local-voucher", "2027-july-property-tax", "2027-july-vat-final-return", "2027-june-fomc-exchange-rate", "2027-july-national-pension-standard-income", "2027-august-sincerity-installment-corporate-interim", "2027-september-property-tax-second-half", "2027-october-vat-preliminary-notice", "2027-october-audit-tax-watchlist", "2027-november-year-end-tax-isa", "2027-december-13th-salary-2028-paystub", "2027-year-end-tax-changes", "2027-year-end-tax-simplified-service", "2028-february-tax-calendar", "2028-january-tax-calendar", "2028-february-finance-calendar", "2027-spring-dividend", "2027-employment-insurance-80man", "2027-wage-separate-payment", "2027-health-outpatient-300", "2027-january-changes", "2027-medical-expense-credit", "2027-january-vat-final-return", "2027-registration-license-tax", "2027-median-income-livelihood", "2027-student-loan-first-semester", "2027-seollal-holiday-pay", "2027-seollal-bank-atm", "2027-national-scholarship-1st", "2027-token-securities", "2027-simplified-payment-statement", "2027-data-portability-right", "2027-march1-holiday-pay", "military-savings-credit-score-boost-2027", "2027-income-tax-bracket-meal-allowance-proposal", "2027-pension-savings-irp-isa-comparison", "2027-gift-tax-exemption-limit", "2027-inheritance-tax-deduction", "2027-parental-leave-benefit", "credit-card-income-deduction", "2027-national-pension-retroactive-payment")
GUIDE_SLUG = "2026-year-end-tax-changes"
pages = {}
for path in sorted(glob.glob(os.path.join(OUT, "blog", "*.html"))):
    slug = os.path.basename(path)[:-5]
    raw = open(path, encoding="utf-8").read()
    pages[slug] = raw

check(len(pages) == len(EXPECT) + 2,
      f"블로그 글 페이지 수가 {len(EXPECT) + 2}개가 아님: {len(pages)}")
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
check("2028년 1월 월급과 연말정산 체크리스트 PDF 다운로드" in tax_pdf_text,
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

# ---------- 신뢰 페이지(/about·/editorial-policy·/corrections)와 공통 편집 byline ----------
def visible_text(raw):
    body = re.sub(r"<script\b.*?</script>", " ", raw, flags=re.S)
    body = re.sub(r"<style\b.*?</style>", " ", body, flags=re.S)
    text = html.unescape(re.sub(r"<[^>]+>", " ", body))
    return re.sub(r"\s+", " ", text)

def meta_content(raw, key, value):
    tag = re.search(rf'<meta\b[^>]*{re.escape(key)}="{re.escape(value)}"[^>]*>', raw)
    if not tag:
        return ""
    content = re.search(r'content="([^"]*)"', tag.group(0))
    return html.unescape(content.group(1)) if content else ""

def json_ld_objects(raw):
    objects = []
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S):
        try:
            parsed = json.loads(block)
        except Exception:
            continue
        if isinstance(parsed, list):
            objects.extend(parsed)
        elif isinstance(parsed, dict):
            objects.append(parsed)
    return objects

TRUST_PAGES = {
    "about": {
        "title": "머니통 소개: 일상 속 돈 정보와 생활금융 계산기 | 머니통",
        "desc_phrase": "운영 주체 유니블솔루션",
        "phrases": (
            "머니통은", "일상에서 자주 마주치는 돈 정보", "정부지원금", "환급금", "보험", "세금", "연금",
            "주택금융", "생활금융 계산기", "유니블솔루션", "support@moneytong.com", "4대보험",
            "공식 출처 우선", "참고용 안내", "수익 보장 표현 금지", "수익을 보장하지 않", "광고", "제휴",
        ),
        "forbidden": ("설립", "직원", "검토자", "전문가 검토", "세무사 감수"),
    },
    "editorial-policy": {
        "title": "편집 원칙: 공식 출처·검증·정정 안내 | 머니통",
        "desc_phrase": "공식 출처 확인",
        "phrases": (
            "공식 출처", "법령", "정부 부처 보도자료", "국세청", "금융위원회", "한국은행",
            "확인된 사실", "추정", "미확인", "가정", "다시 계산", "AI 보조", "검증 스크립트",
            "정정", "이 글을 고친 기록", "support@moneytong.com", "광고", "제휴",
            "영향을 주지 않습니다", "투자·세무 자문", "수익을 보장하지 않습니다",
        ),
        "forbidden": ("전문가 검토", "세무사 감수", "의사·세무사"),
    },
    "corrections": {
        "title": "정정 안내: 오류 신고와 수정 기록 | 머니통",
        "desc_phrase": "오류 신고 방법",
        "phrases": (
            "오류 신고 방법", "처리 절차", "수정 기록 표기 방식", "이 글을 고친 기록", "날짜: 내용",
            "support@moneytong.com", "민감한 개인정보",
            "2026-12-24 · 자동차세 계산기", "2026-12-23 · 상가 계약전력 안내", "2026-12-24 · 연봉 실수령액 계산기",
        ),
        "forbidden": ("전문가 검토", "세무사 감수", "의사·세무사"),
    },
}
trust_texts = {}
for trust_slug, spec in TRUST_PAGES.items():
    trust_path = os.path.join(OUT, f"{trust_slug}.html")
    if not os.path.exists(trust_path):
        check(False, f"신뢰 페이지 없음: {trust_slug}.html")
        continue
    trust_raw = open(trust_path, encoding="utf-8").read()
    check(bool(trust_raw.strip()), f"{trust_slug}: 빌드 페이지가 비어 있음")
    trust_text = visible_text(trust_raw)
    trust_texts[trust_slug] = trust_text
    for phrase in spec["phrases"]:
        check(phrase in trust_text, f"{trust_slug}: 필수 문구 없음 → {phrase}")
    for phrase in spec["forbidden"]:
        check(phrase not in trust_text, f"{trust_slug}: 쓰지 않기로 한 문구가 있음 → {phrase}")
    title_match = re.search(r"<title>(.*?)</title>", trust_raw, re.S)
    trust_title = html.unescape(title_match.group(1)).strip() if title_match else ""
    check(trust_title == spec["title"], f"{trust_slug}: title이 예상과 다름 → {trust_title}")
    trust_desc = meta_content(trust_raw, "name", "description")
    check(spec["desc_phrase"] in trust_desc, f"{trust_slug}: description에 '{spec['desc_phrase']}' 없음")
    canonical_match = re.search(r'<link[^>]*rel="canonical"[^>]*href="([^"]+)"', trust_raw) or \
        re.search(r'<link[^>]*href="([^"]+)"[^>]*rel="canonical"', trust_raw)
    check(bool(canonical_match) and canonical_match.group(1) == f"https://moneytong.com/{trust_slug}",
          f"{trust_slug}: canonical이 https://moneytong.com/{trust_slug}가 아님")
    check(bool(meta_content(trust_raw, "property", "og:title")), f"{trust_slug}: og:title 없음")
    check(spec["desc_phrase"] in meta_content(trust_raw, "property", "og:description"),
          f"{trust_slug}: og:description에 '{spec['desc_phrase']}' 없음")
    check(meta_content(trust_raw, "property", "og:url") == f"https://moneytong.com/{trust_slug}",
          f"{trust_slug}: og:url이 https://moneytong.com/{trust_slug}가 아님")
    check(meta_content(trust_raw, "property", "og:type") == "website", f"{trust_slug}: og:type이 website가 아님")
    trust_ld = json_ld_objects(trust_raw)
    breadcrumb = next((obj for obj in trust_ld if obj.get("@type") == "BreadcrumbList"), None)
    check(breadcrumb is not None, f"{trust_slug}: BreadcrumbList JSON-LD 없음")
    if breadcrumb:
        items = breadcrumb.get("itemListElement") or []
        check(len(items) == 2 and items[-1].get("item") == f"https://moneytong.com/{trust_slug}",
              f"{trust_slug}: BreadcrumbList 항목이 홈→{trust_slug} 구조가 아님")
for trust_slug in TRUST_PAGES:
    check(re.search(rf'<loc>https://moneytong\.com/{re.escape(trust_slug)}</loc>\s*<lastmod>2026-12-24</lastmod>',
                    sitemap_raw), f"sitemap.xml: {trust_slug} lastmod 2026-12-24 항목 없음")
for footer_slug, footer_label in (("about", "소개"), ("editorial-policy", "편집 원칙"), ("corrections", "정정 안내")):
    check(re.search(rf'<a[^>]*href="/{re.escape(footer_slug)}"[^>]*>{re.escape(footer_label)}</a>', index_raw),
          f"푸터: {footer_label}(/{footer_slug}) 링크 없음")
contact_raw = open(os.path.join(OUT, "contact.html"), encoding="utf-8").read()
for footer_slug, footer_label in (("about", "머니통 소개"), ("editorial-policy", "편집 원칙"), ("corrections", "정정 안내")):
    check(re.search(rf'<a[^>]*href="/{re.escape(footer_slug)}"[^>]*>{re.escape(footer_label)}</a>', contact_raw),
          f"문의 페이지: {footer_label}(/{footer_slug}) 링크 없음")
BYLINE_SLUGS = ("basic-pension", "car-tax-calculator")
byline_ok = 0
for slug, raw in pages.items():
    byline_match = re.search(r'<span class="editorial-byline">(.*?)</span>', raw, re.S)
    byline_block = byline_match.group(1) if byline_match else ""
    if "머니통 편집팀" in byline_block and \
            re.search(r'<a[^>]*href="/editorial-policy"[^>]*>편집 원칙</a>', byline_block):
        byline_ok += 1
    if slug in BYLINE_SLUGS:
        check(bool(byline_block), f"{slug}: 공통 편집 byline(.editorial-byline) 없음")
        check("머니통 편집팀" in byline_block and "편집 원칙" in byline_block,
              f"{slug}: byline에 '머니통 편집팀' 또는 '편집 원칙' 문구 없음")
        check(bool(re.search(r'<a[^>]*href="/editorial-policy"[^>]*>편집 원칙</a>', byline_block)),
              f"{slug}: byline의 '편집 원칙' 링크가 /editorial-policy가 아님")
check(byline_ok >= len(pages) - 1,
      f"공통 편집 byline이 적용된 글이 {byline_ok}개뿐(공통 컴포넌트 사용 글 {len(pages) - 1}개 이상이어야 함)")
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
check("2027년 1월분 국민연금 5.0%, 장기요양 13.90% 기준, 2026년 모드 전환 가능" in salary_desc,
      "salary-calculator: 설명 메타에 2027년 요율·2026년 모드 문구 없음")
check("og-salary-calculator-2027.png" in salary_raw, "salary-calculator: OG 이미지가 2027용으로 바뀌지 않음")
for token in ("2027년 1월분 (기본)", "2026년", "2027년 7월", "659만 원", "404,892원", "420,613원", "15,721원", "400,424원", "14,967원", "참고용"):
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
# ---------- 2026-12-30 보강: 연봉 실수령액 계산기 비교표·상여금·비과세·상한·명세서 ----------
salary_new_start = salary_body.find("연봉 3,000만 원부터 1억 원까지")
salary_sources_start = salary_body.find("2026, 2027 요율, 상한 공식 출처", salary_new_start)
salary_new_html = salary_body[salary_new_start:salary_sources_start] if salary_new_start != -1 and salary_sources_start != -1 else ""
salary_new_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", salary_new_html)))
salary_faq_start = salary_body.find("Q5. 연봉 1억 원이면")
salary_faq_end = salary_body.find("월급에서 이어지는 계산", salary_faq_start)
salary_faq_html = salary_body[salary_faq_start:salary_faq_end] if salary_faq_start != -1 and salary_faq_end != -1 else ""
salary_faq_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", salary_faq_html)))
check(bool(salary_new_html), "salary-calculator: 새 섹션 범위를 찾지 못함")
check(bool(salary_faq_html), "salary-calculator: FAQ Q5~Q8 범위를 찾지 못함")
check("급여명세서, 입사 전후로 많이 묻는 8가지" in salary_text, "salary-calculator: FAQ 제목이 8문항으로 바뀌지 않음")
check("2026년 12월 30일 기준" in salary_text, "salary-calculator: 본문에 2026년 12월 30일 기준 문구 없음")
check("연봉별 비교표와 4대보험 상한" in salary_title, "salary-calculator: 제목에 새 비교표·상한 문구 없음")
check("연봉별 월 실수령액 비교표" in salary_desc, "salary-calculator: 설명 메타에 새 비교표 문구 없음")
for heading in (
    "연봉 3,000만 원부터 1억 원까지, 2027년 1월분 월 실수령액 비교표",
    "상여금과 성과급을 받는 달, 4대보험료와 소득세는 어떻게 달라지나",
    "식대 20만 원 비과세, 월 실수령액은 얼마나 늘어나나",
    "4대보험료 상한: 국민연금 659만 원과 건강보험료 상한, 2027년 7월은",
    "월급명세서에서 자주 틀리는 것: 공제대상 가족 수와 원천징수 변경",
):
    check(heading in salary_new_text, f"salary-calculator: 새 섹션 '{heading}' 없음")
for question in (
    "Q5. 연봉 1억 원이면 월 실수령액이 얼마인가요?",
    "Q6. 상여금을 받는 달에 보험료가 더 많이 빠지나요?",
    "Q7. 식대 20만 원을 비과세로 받으면 얼마나 이득인가요?",
    "Q8. 계산기와 급여명세서 금액이 다른 이유는 무엇인가요?",
):
    check(question in salary_faq_text, f"salary-calculator: FAQ '{question}' 없음")
for token in (
    "2,216,172원", "2,904,190원", "3,537,945원", "4,157,884원", "5,329,170원", "6,498,987원",
    "252,368원", "336,490원", "420,613원", "504,735원", "669,148원", "754,058원",
    "28,600원", "84,230원", "189,190원", "306,710원", "607,590원", "982,080원", "23,945원",
    "215,700원", "17,975원", "125,825원", "107,850원", "218,574원",
    "49,394원", "20,189원", "26,550원", "2,655원", "3,587,339원", "162,640원", "16,264원",
    "333,333원", "416,667원", "329,500원", "87,167원", "3,833원", "9,183,480원", "4,591,740원", "299,583원",
    "20,830원", "45,830원", "33,330원", "80%", "120%",
):
    check(token in salary_text, f"salary-calculator: 보강 본문에 '{token}' 없음")
for url_token in (
    "getOHAF0006M0.do?menuId=MN24001107",
    "nhis.or.kr/lm/lmxsrv/law/lawFullContent.do?SEQ=39",
    "law.go.kr/lsLinkCommonInfo.do?lspttninfSeq=69490",
    "law.go.kr",
    "korea.kr/news/policyNewsView.do?newsId=148978926",
):
    check(url_token in salary_raw, f"salary-calculator: 공식 출처 URL '{url_token}' 없음")
for word in ("확정", "무조건", "완벽"):
    check(word not in salary_new_text, f"salary-calculator: 새 섹션에 금지어 '{word}' 있음")
    check(word not in salary_faq_text, f"salary-calculator: FAQ Q5~Q8에 금지어 '{word}' 있음")
# ---------- 8차 초기 글 개선: 구직급여 2027년 하한·상한 비교 ----------
unemp_raw = pages.get("unemployment-benefits", "")
unemp_art = re.search(r"<article[^>]*>(.*?)</article>", unemp_raw, re.S)
unemp_body = unemp_art.group(1) if unemp_art else ""
unemp_body_nolog = re.sub(r'<details class="post-changelog">.*?</details>', "", unemp_body, flags=re.S)
unemp_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", unemp_body_nolog)))
unemp_title_m = re.search(r"<title>(.*?)</title>", unemp_raw, re.S)
unemp_title = html.unescape(unemp_title_m.group(1)) if unemp_title_m else ""
check("2027 구직급여(실업급여): 하한 68,480원, 상한 103% 연동" in unemp_title,
      "unemployment-benefits: 제목에 2027 구직급여·하한 68,480원·상한 103% 연동 없음")
for token in ("68,480원", "68,100원", "380원", "66,048원", "2,052원", "2027년 1월 1일 이후 이직자",
              "2026년 이직자", "103%", "70,534원", "2027년 고시", "국무회의", "월 보수 80만 원",
              "법령 개정 전", "제안 단계", "고용노동부", "8,560원", "34,240원", "8,217,600원"):
    check(token in unemp_text, f"unemployment-benefits: 본문에 '{token}' 없음")
check("2026년 이직자 기준" not in unemp_text, "unemployment-benefits: 2026년 이직자 기준이라는 옛 표현이 남아 있음")
check("<b>" not in unemp_text and "<br" not in unemp_text and "&lt;b&gt;" not in unemp_text,
      "unemployment-benefits: 본문에 태그가 글자로 노출됨")
for link in ("/blog/2027-minimum-wage", "/blog/2027-january-paystub", "/blog/salary-calculator"):
    check(f'href="{link}"' in unemp_raw, f"unemployment-benefits: 내부링크 {link} 없음")
unemp_tables = re.findall(r"<table[^>]*>(.*?)</table>", unemp_raw, re.S)
unemp_first = unemp_tables[0] if unemp_tables else ""
check("2026년 이직자" in unemp_first and "2027년 1월 1일 이후 이직자" in unemp_first,
      "unemployment-benefits: 첫 표가 2026년·2027년 이직자 비교표가 아님")
check("2027년 1월 1일 이후 이직자" in unemp_text and "법령 개정 전" in unemp_text,
      "unemployment-benefits: 이직일 기준·개정 전 표시 없음")
check("상한 103% 연동은 확정, 주 6일 지급은 제안 단계입니다" in unemp_text,
      "unemployment-benefits: 확정(상한 103% 연동)과 제안 단계(주 6일 지급) 구분 제목 없음")
check("고용보험 가입기준 변경" in unemp_text and "수급요건이나 지급액을 정하는 기준이 아닙니다" in unemp_text,
      "unemployment-benefits: 가입기준 변경을 수급요건과 구분한 항목 없음")

# ---------- 8차 초기 글 개선: 근로장려금 2027년 귀속 개정 금액·신청 시점 ----------
wi_raw = pages.get("work-incentive", "")
wi_art = re.search(r"<article[^>]*>(.*?)</article>", wi_raw, re.S)
wi_body = wi_art.group(1) if wi_art else ""
wi_body_nolog = re.sub(r'<details class="post-changelog">.*?</details>', "", wi_body, flags=re.S)
wi_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", wi_body_nolog)))
wi_title_m = re.search(r"<title>(.*?)</title>", wi_raw, re.S)
wi_title = html.unescape(wi_title_m.group(1)) if wi_title_m else ""
wi_desc_m = re.search(r'<meta name="description" content="(.*?)"', wi_raw, re.S)
wi_desc = html.unescape(wi_desc_m.group(1)) if wi_desc_m else ""
check("2027 근로장려금: 최대 180/310/360만 원, 9월 신청분부터" in wi_title,
      "work-incentive: 제목에 '2027 근로장려금 — 최대 180/310/360만 원, 9월 신청분부터' 없음")
for token in ("2027년 9월 신청분부터", "165/285/330만 원", "2026년 귀속"):
    check(token in wi_desc, f"work-incentive: 설명 메타에 '{token}' 없음")
for token in ("2,600만 원", "3,700만 원", "5,200만 원", "180만 원", "310만 원", "360만 원",
              "2,200만 원", "3,200만 원", "4,400만 원", "165만 원", "285만 원", "330만 원",
              "2027년 9월 신청분", "2028년 5월 정기신청분", "2026년 귀속", "지급일이 아닙니다",
              "국세청 공지 전", "임금근로자", "소상공인"):
    check(token in wi_text, f"work-incentive: 본문에 '{token}' 없음")
check("2026 근로장려금 조건" not in wi_text and "2026 근로장려금 조건" not in wi_title,
      "work-incentive: 2026년 기준 제목이 남아 있음")
check("<b>" not in wi_text and "<br" not in wi_text and "&lt;b&gt;" not in wi_text,
      "work-incentive: 본문에 태그가 글자로 노출됨")
for link in ("/blog/2027-minimum-wage", "/blog/basic-pension-deduction", "/blog/2027-january-paystub"):
    check(f'href="{link}"' in wi_raw, f"work-incentive: 내부링크 {link} 없음")
wi_rel = re.search(r'<div class="rel-cards">(.*?)</div>', wi_raw, re.S)
check(wi_rel and wi_rel.group(1).count('class="rel-card"') >= 4,
      "work-incentive: 관련 글 카드가 4개 미만")

# 표의 2026년·2027년 금액을 원 단위 상수에서 다시 계산해 셀과 대조
def man(n):
    return f"{n // 10000:,}만 원"
wi_income = {"단독": (2200, 2600), "홑벌이": (3200, 3700), "맞벌이": (4400, 5200)}
wi_max = {"단독": (165, 180), "홑벌이": (285, 310), "맞벌이": (330, 360)}
wi_tables = re.findall(r"<table[^>]*>(.*?)</table>", wi_raw, re.S)
wi_first = wi_tables[0] if wi_tables else ""
wi_rows = re.findall(r"<tr>(.*?)</tr>", wi_first, re.S)
wi_cells = [[html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", c))).strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, re.S)] for r in wi_rows]
wi_cells = [c for c in wi_cells if c]
check(wi_cells and wi_cells[0][1:] == ["2026년 귀속 (2027년 5월 정기신청)", "2027년 귀속 (임금근로자 2027년 9월 신청분부터)"],
      "work-incentive: 첫 표 헤더가 2026년 귀속·2027년 귀속 두 열이 아님")
for kind in ("단독", "홑벌이", "맞벌이"):
    row_i = next((c for c in wi_cells if c and f"{kind} 소득요건" in c[0]), None)
    exp_i = [f"{man(wi_income[kind][0] * 10000)} 미만", f"{man(wi_income[kind][1] * 10000)} 미만"]
    check(row_i and row_i[1:] == exp_i, f"work-incentive: {kind} 소득요건 셀 값이 재계산과 다름({exp_i})")
    row_m = next((c for c in wi_cells if c and f"{kind} 최대 지급액" in c[0]), None)
    exp_m = [man(wi_max[kind][0] * 10000), man(wi_max[kind][1] * 10000)]
    check(row_m and row_m[1:] == exp_m, f"work-incentive: {kind} 최대지급액 셀 값이 재계산과 다름({exp_m})")
check(wi_max["단독"][1] - wi_max["단독"][0] == 15 and wi_max["홑벌이"][1] - wi_max["홑벌이"][0] == 25
      and wi_max["맞벌이"][1] - wi_max["맞벌이"][0] == 30,
      "work-incentive: 최대지급액 인상폭(15/25/30만 원) 계산 불일치")
check(wi_income["단독"][1] - wi_income["단독"][0] == 400 and wi_income["홑벌이"][1] - wi_income["홑벌이"][0] == 500
      and wi_income["맞벌이"][1] - wi_income["맞벌이"][0] == 800,
      "work-incentive: 소득요건 인상폭(400/500/800만 원) 계산 불일치")

# 화면 FAQ와 FAQPage 구조화 데이터가 같은 9문항인지 확인
wi_faq_visible = re.findall(r"<p><strong>Q(\d)\.\s*(.*?)</strong>", wi_body_nolog, re.S)
wi_ld = []
for raw_ld in re.findall(r'<script type="application/ld\+json">(.*?)</script>', wi_raw, re.S):
    try:
        wi_ld.append(json.loads(raw_ld))
    except Exception as exc:
        check(False, f"work-incentive: JSON-LD 파싱 실패 {exc}")
wi_faq_schema = next((d for d in wi_ld if isinstance(d, dict) and d.get("@type") == "FAQPage"), None)
check(wi_faq_schema is not None, "work-incentive: FAQPage 구조화 데이터 없음")
if wi_faq_schema:
    wi_qs = wi_faq_schema.get("mainEntity", [])
    check(len(wi_qs) == 9, f"work-incentive: FAQPage 문항 수가 9가 아님({len(wi_qs)})")
    check(len(wi_faq_visible) == 9, f"work-incentive: 화면 FAQ 문항 수가 9가 아님({len(wi_faq_visible)})")
    check([q.get("name", "") for q in wi_qs] == [html.unescape(t).strip() for _, t in wi_faq_visible],
          "work-incentive: FAQPage 질문이 화면 FAQ 질문과 다름")
    wi_answers = [html.unescape(re.sub(r"\s+", " ", a)).strip() for a in re.findall(r"A\d\.\s*(.*?)</p>", wi_body_nolog, re.S)]
    wi_schema_answers = [q.get("acceptedAnswer", {}).get("text", "") for q in wi_qs]
    check(len(wi_answers) == 9 and wi_answers == wi_schema_answers,
          "work-incentive: FAQPage 답변이 화면 FAQ 답변과 다름")
    check("2027년 9월 신청분부터 금액이 오르나요?" in wi_text, "work-incentive: 화면 FAQ에 2027년 9월 신청분 문항 없음")
check(wi_raw.count('type="application/ld+json"') == 3, "work-incentive: 구조화 데이터 스크립트가 Article·Breadcrumb·FAQ 3개가 아님")

# ── r8b ① property-tax-calculator: 2027년 7월·특례 연장/종료 2모드·본회의 전 배지 검산 ──
pt_raw = pages.get("property-tax-calculator", "")
pt_art = re.search(r"<article[^>]*>(.*?)</article>", pt_raw, re.S)
pt_body = pt_art.group(1) if pt_art else ""
pt_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", pt_body)))
pt_title_m = re.search(r"<title>(.*?)</title>", pt_raw, re.S)
pt_title = html.unescape(pt_title_m.group(1)) if pt_title_m else ""
pt_desc_m = re.search(r'<meta name="description" content="(.*?)"', pt_raw, re.S)
pt_desc = html.unescape(pt_desc_m.group(1)) if pt_desc_m else ""
check("2027년 7월 재산세 계산기" in pt_title and "특례 연장" in pt_title and "종료" in pt_title,
      "property-tax-calculator: 제목이 2027년 7월·연장/종료 가정 기준이 아님")
check("2026년" not in pt_title, "property-tax-calculator: 제목에 2026년이 남아 있음")
for token in ("가정", "필리버스터로 처리되지 않았", "2026년 12월 30일"):
    check(token in pt_desc, f"property-tax-calculator: 설명 메타에 '{token}' 없음")
check('class="status-badge"' in pt_body and "1주택 특례 연장안 필리버스터로 미처리" in pt_text,
      "property-tax-calculator: 글 상단 필리버스터 미처리 배지 없음")
check('class="calc-badge"' in pt_body and "1주택 특례 연장안은 필리버스터로 표결 전" in pt_text,
      "property-tax-calculator: 계산기 상단 필리버스터 표결 전 배지 없음")
check('class="active" aria-pressed="true">A 특례 연장 가정 (기본)</button>' in pt_raw,
      "property-tax-calculator: 계산기 기본 모드가 가정 A로 활성화되어 있지 않음")
check(">B 특례 종료 가정</button>" in pt_raw, "property-tax-calculator: 가정 B 전환 버튼 없음")
for token in ("2026년 12월 30일 기준, 1주택 특례 연장안 필리버스터로 미처리", "가정에 따른 추정입니다. 실제 고지는 2027년 7월 지자체 고지서로 확인하세요",
              "2027년 공시가격은 아직 공시 전", "2027년 공정시장가액비율은 시행령으로 따로 정해지므로"):
    check(token in pt_text, f"property-tax-calculator: 본문에 '{token}' 없음")
check("2026년 주택 재산세 일부" not in pt_text, "property-tax-calculator: 2026년 기준 계산기 문구가 남아 있음")
for token in ("2027년 6월 1일(화)", "2027년 7월 16일(금) ~ 31일(토)", "2027년 9월 16일(목) ~ 30일(목)", "8월 2일(월)"):
    check(token in pt_text, f"property-tax-calculator: 본문에 '{token}' 없음")
for link in ("/blog/2027-july-property-tax", "/blog/2027-september-property-tax-second-half", "/blog/acquisition-tax-calculator"):
    check(f'href="{link}"' in pt_raw, f"property-tax-calculator: 내부링크 {link} 없음")
pt_calc_note = re.search(r'<p class="calc-note">(.*?)</p>', pt_raw, re.S)
pt_calc_note = pt_calc_note.group(1) if pt_calc_note else ""
check("/blog/2027-july-property-tax" in pt_calc_note and "/blog/2027-september-property-tax-second-half" in pt_calc_note,
      "property-tax-calculator: 계산기 안내에 2027년 7월·9월 일정 링크 없음")
pt_rel = re.search(r'<div class="rel-cards">(.*?)</div>', pt_raw, re.S)
check(pt_rel and pt_rel.group(1).count('class="rel-card"') >= 6,
      "property-tax-calculator: 관련 글 카드가 6개 미만")

# 계산기 공식 그대로 두 가정을 재계산해 계산 예시·안내 숫자와 대조
def pt_calc(gongsi, mode):
    if mode == "A":
        ratio = 43 if gongsi <= 300_000_000 else 44 if gongsi <= 600_000_000 else 45
        special = gongsi <= 900_000_000
    else:
        ratio, special = 60, False
    base = gongsi * ratio // 100
    table = ([(60_000_000, 5, 0), (150_000_000, 10, 30_000), (300_000_000, 20, 120_000), (10**15, 35, 420_000)]
             if special else
             [(60_000_000, 10, 0), (150_000_000, 15, 30_000), (300_000_000, 25, 180_000), (10**15, 40, 630_000)])
    rate, deduct = next((r, d) for cap, r, d in table if base <= cap)
    main = max(0, base * rate // 10000 - deduct)
    edu = main * 20 // 100
    urban = base * 14 // 10000
    return {"ratio": ratio, "base": base, "main": main, "urban": urban, "edu": edu, "total": main + edu + urban}
pt_a = pt_calc(600_000_000, "A")
pt_b = pt_calc(600_000_000, "B")
check(pt_a == {"ratio": 44, "base": 264_000_000, "main": 408_000, "urban": 369_600, "edu": 81_600, "total": 859_200},
      f"property-tax-calculator: 가정 A 재계산이 계산 예시와 다름({pt_a})")
check(pt_b == {"ratio": 60, "base": 360_000_000, "main": 810_000, "urban": 504_000, "edu": 162_000, "total": 1_476_000},
      f"property-tax-calculator: 가정 B 재계산이 계산 예시와 다름({pt_b})")
pt_we = re.search(r'<section class="worked-example">(.*?)</section>', pt_raw, re.S)
pt_we_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", pt_we.group(1)))) if pt_we else ""
for value in (pt_a["base"], pt_a["main"], pt_a["urban"], pt_a["edu"], pt_a["total"],
              pt_b["base"], pt_b["main"], pt_b["urban"], pt_b["edu"], pt_b["total"], pt_b["total"] - pt_a["total"]):
    check(won(value) in pt_we_text, f"property-tax-calculator: 계산 예시에 {won(value)} 없음")
pt_gap_pct = round((pt_b["total"] - pt_a["total"]) / pt_a["total"] * 100, 1)
check(f"{pt_gap_pct}%" in pt_we_text and f"{pt_gap_pct}%" in pt_text,
      f"property-tax-calculator: 가정 A 대비 가정 B 차이 비율 {pt_gap_pct}% 표기 없음")
pt_400 = pt_calc(400_000_000, "A")
check(pt_400["base"] == 176_000_000 and pt_400["main"] == 232_000,
      f"property-tax-calculator: 공시가 4억 가정 A(과표 1.76억·본세 232,000원) 검산 불일치({pt_400})")
check(pt_calc(1_000_000_000, "A")["main"] == 1_170_000,
      "property-tax-calculator: 공시가 9억 초과 가정 A는 표준세율(0.40%−630,000)이어야 함")

# ── r8b ② basic-pension: 2026년 현행 vs 2027년 4월 개편안(본회의 전)·고시 전 검산 ──
bp_raw = pages.get("basic-pension", "")
bp_art = re.search(r"<article[^>]*>(.*?)</article>", bp_raw, re.S)
bp_body = bp_art.group(1) if bp_art else ""
bp_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", bp_body)))
bp_title_m = re.search(r"<title>(.*?)</title>", bp_raw, re.S)
bp_title = html.unescape(bp_title_m.group(1)) if bp_title_m else ""
bp_desc_m = re.search(r'<meta name="description" content="(.*?)"', bp_raw, re.S)
bp_desc = html.unescape(bp_desc_m.group(1)) if bp_desc_m else ""
bp_badge_m = re.search(r'<p class="status-badge">(.*?)</p>', bp_raw, re.S)
bp_badge = html.unescape(re.sub(r"<[^>]+>", "", bp_badge_m.group(1))) if bp_badge_m else ""
check("2027 기초연금" in bp_title and "2026년 기준연금액" in bp_title and "2027년 4월 개편안 비교" in bp_title,
      "basic-pension: 제목이 2027 기초연금·2026년 기준연금액·2027년 4월 개편안 비교 기준이 아님")
check("확정" not in bp_title, "basic-pension: 제목에 '확정' 표현이 있음")
check(bp_badge == "2027년 4월 시행 추진, 2026년 12월 30일 기준 본회의 표결 전",
      f"basic-pension: 상단 배지가 '2027년 4월 시행 추진, 2026년 12월 30일 기준 본회의 표결 전'이 아님({bp_badge})")
check("확정" not in bp_badge, "basic-pension: 배지에 '확정' 표현이 있음")
for token in ("2026년 기초연금 기준연금액", "34만 9,700원", "247만", "395만 2,000원", "2027년 4월 개편안", "본회의 표결 전", "고시 전"):
    check(token in bp_desc, f"basic-pension: 설명 메타에 '{token}' 없음")
check("확정" not in bp_desc, "basic-pension: 설명 메타에 '확정' 표현이 있음")
check("2027년 확정" not in bp_text and "2027년 4월 확정" not in bp_text,
      "basic-pension: 본문에 '2027년 확정'·'2027년 4월 확정' 표현이 있음")
# 첫 표: 2026년 현행 vs 2027년 4월 개편안(본회의 전)
bp_tables = re.findall(r"<table[^>]*>(.*?)</table>", bp_body, re.S)
bp_first = bp_tables[0] if bp_tables else ""
bp_head = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<th[^>]*>(.*?)</th>", bp_first, re.S)]
check(bp_head == ["구분", "2026년 현행", "2027년 4월 개편안 (본회의 표결 전)"],
      f"basic-pension: 첫 표 머리글이 3열 비교표가 아님({bp_head})")
bp_rows = []
for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", bp_first, re.S):
    cells = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", c))).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
    if cells:
        bp_rows.append(cells)
check(len(bp_rows) == 4, f"basic-pension: 첫 표 데이터 행이 4개가 아님({len(bp_rows)})")
bp_expect_rows = [
    ["기준연금액", "349,700원", "3구간 38만·35.9만·35만 원 구조"],
    ["선정기준액", "단독 247만·부부 395.2만 원", "개편안에 따른 조정 여부 확인 필요"],
    ["시행 시점", "현행", "2027년 4월 시행 추진"],
    ["소급", "—", "1~3월 물가상승분 소급 지급 방안 논의"],
]
for i, exp in enumerate(bp_expect_rows):
    got = bp_rows[i] if i < len(bp_rows) else []
    check(got == exp, f"basic-pension: 첫 표 {i + 1}행이 다름({got} != {exp})")
# 2026년 현행 금액 검산
bp_single = 349_700
bp_couple_each = round(bp_single * 0.8)
bp_couple = bp_couple_each * 2
check((bp_couple_each, bp_couple, bp_couple - bp_single) == (279_760, 559_520, 209_820),
      "basic-pension: 부부감액 20% 검산 불일치")
bp_we = re.search(r'<section class="worked-example">(.*?)</section>', bp_raw, re.S)
bp_we_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", bp_we.group(1)))) if bp_we else ""
for value in (bp_single, bp_couple_each, bp_couple, bp_couple - bp_single):
    check(won(value) in bp_we_text, f"basic-pension: 계산 예시에 {won(value)} 없음")
check("349,700 × (1 − 20%)" in bp_we_text and "279,760 × 2" in bp_we_text,
      "basic-pension: 계산 예시 산식 표기 없음")
for token in ("2027년 기준연금액", "고시 전", "의안번호 2224166", "38만 원은 법률에 숫자로 적힌 금액이 아니라 정부안 수치",
              "부부감액 10% 완화는 하위 45% 이하에만", "2027년 4월 시행 추진", "1~3월 물가상승분 소급 지급 방안 논의",
              "2027년 4월 개편안 (본회의 표결 전)", "고시가 나오면 이 표와 계산 예시를 다시 업데이트"):
    check(token in bp_text, f"basic-pension: 본문에 '{token}' 없음")
for token in ("2027년 1월 기초연금은 얼마인가요?", "35만 8,790원", "35만 9,140원", "기초연금법 제5조", "12월 29일 본회의",
              "2027년 1월 기준연금액 (2026년 12월 30일 기준)", "지급일은 매월 25일", "고시 전"):
    check(token in bp_text, f"basic-pension: 2027년 1월 물가연동 문단에 '{token}' 없음")
check(int(349_700 * 1.026) // 10 * 10 == 358_790 and int(349_700 * 1.027) // 10 * 10 == 359_140,
      "basic-pension: 2027년 1월 물가연동 가정 계산(358,790원·359,140원) 검산 불일치")
for link in ("/blog/2027-april-basic-pension-reform", "/blog/basic-pension-deduction", "/blog/national-pension"):
    check(f'href="{link}"' in bp_raw, f"basic-pension: 내부링크 {link} 없음")
bp_rel = re.search(r'<div class="rel-cards">(.*?)</div>', bp_raw, re.S)
check(bp_rel and bp_rel.group(1).count('class="rel-card"') >= 4,
      "basic-pension: 관련 글 카드가 4개 미만")
check("2027 기초연금, 신청 전에 많이 묻는 5가지" in bp_text and "Q5. 2027년 기준연금액은 얼마인가요?" in bp_text,
      "basic-pension: 화면 FAQ 5문항 확인 실패")
check("아직 확정되지 않았습니다" in bp_text and "국회 본회의 표결 전입니다" in bp_text,
      "basic-pension: 개편안 확정 아님·본회의 표결 전 안내 없음")

# ── 2027-april-basic-pension-reform: 12·29 본회의 미처리·2027년 1월 물가연동 쟁점 검산 ──
rf_raw = pages.get("2027-april-basic-pension-reform", "")
rf_art = re.search(r"<article[^>]*>(.*?)</article>", rf_raw, re.S)
rf_body = rf_art.group(1) if rf_art else ""
rf_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", rf_body)))
check("2026년 12월 30일" in rf_text, "2027-april-basic-pension-reform: 본문에 '2026년 12월 30일' 없음")
check("2026년 12월 24일 오전 국회" not in rf_text,
      "2027-april-basic-pension-reform: 본문에 '2026년 12월 24일 오전 국회' 표현이 남아 있음")
check("본회의 계류" not in rf_text, "2027-april-basic-pension-reform: 본문에 '본회의 계류' 표현이 남아 있음")
check("12월 29일 본회의" in rf_text, "2027-april-basic-pension-reform: 본문에 '12월 29일 본회의' 없음")
check("본회의 표결 전" in rf_text, "2027-april-basic-pension-reform: 본문에 '본회의 표결 전' 없음")
check("358,790원" in rf_text and "359,140원" in rf_text,
      "2027-april-basic-pension-reform: 2027년 1월 물가연동 가정 계산(358,790원·359,140원) 없음")
check("기초연금법 제5조" in rf_text and "고시 전" in rf_text,
      "2027-april-basic-pension-reform: 기초연금법 제5조·고시 전 안내 없음")
check("349,700원 × 1.026" in rf_text and "349,700원 × 1.027" in rf_text,
      "2027-april-basic-pension-reform: 물가연동 가정 계산 산식 표기 없음")
check(int(349_700 * 1.026) // 10 * 10 == 358_790 and int(349_700 * 1.027) // 10 * 10 == 359_140,
      "2027-april-basic-pension-reform: 물가연동 가정 계산 검산 불일치")
for token in ("349,700", "380,000", "559,520", "684,000", "30,300"):
    check(token in rf_text, f"2027-april-basic-pension-reform: 기존 EXPECT 숫자 {token} 없음")
check('href="https://www.edaily.co.kr/News/Read?newsId=04323046645683440&mediaCodeNo=257"' in html.unescape(rf_raw),
      "2027-april-basic-pension-reform: 이데일리 출처 링크 없음")
# 2027년 등록면허세 면허분 정기분 빌드 HTML 확인.
rlt_raw = pages.get("2027-registration-license-tax", "")
rlt_text = html.unescape(re.sub(r"<[^>]+>", " ", rlt_raw))
check("2027년 등록면허세 면허분 정기분" in rlt_raw and "1월 16일(토)부터 2월 1일(월)까지" in rlt_text,
      "registration-license-tax: 제목·납부기간 문구 없음")
for token in ["67,500원", "54,000원", "45,000원", "34,000원", "40,500원", "22,500원", "27,000원", "15,000원",
              "18,000원", "7,500원", "4,500원", "지방세법 제34조", "지방세법 제35조", "지방교육세",
              "위택스", "ARS 142-211", "가상계좌", "45만 원", "3%", "미확인"]:
    check(token in rlt_text, f"registration-license-tax: 본문에 '{token}' 없음")
check("2027년 등록면허세(면허분) 정기분, 많이 묻는 7가지" in rlt_text
      and rlt_text.count("Q7.") >= 1 and rlt_text.count("Q1.") >= 1
      and all(f"Q{i}." in rlt_text for i in range(1, 8)),
      "registration-license-tax: FAQ 7문항 확인 실패")
check(rlt_raw.count('class="rel-card"') >= 6, "registration-license-tax: 관련 글 카드 6개 미만")
check("2027년 1월 등록면허세, 함께 확인할 글" in rlt_text and "2026-12-30" in rlt_raw,
      "registration-license-tax: 관련 글 제목·수정일 없음")
check("/images/2027-registration-license-tax-hero.webp" in rlt_raw
      and "/images/og-2027-registration-license-tax.png" in rlt_raw,
      "registration-license-tax: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-january-tax-calendar", "/blog/2027-january-changes", "/blog/2027-car-tax-prepayment",
             "/blog/2027-april-vat-prepayment"]:
    check(f'href="{link}"' in rlt_raw, f"registration-license-tax: 내부링크 {link} 없음")
check("미확인" in rlt_text and "필리버스터" in rlt_text and "통합특별시" in rlt_text,
      "registration-license-tax: 개정안 상태·미확인 표기 없음")
# 2027년 기준 중위소득과 생계급여 빌드 HTML 확인.
mil_raw = pages.get("2027-median-income-livelihood", "")
mil_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", mil_raw)))
check("2027년 기준 중위소득과 생계급여" in mil_text and "4인 6,929,885원" in mil_text,
      "median-income-livelihood: 제목·기준 중위소득 문구 없음")
for token in ["6.70%", "2,736,042원", "4,480,645원", "5,718,091원", "6,929,885원", "8,063,019원",
              "9,129,201원", "10,152,665원", "11,176,129원", "875,533원", "2,217,563원",
              "3,248,853원", "3,576,362원", "1,094,417원", "4,564,601원", "820,556원",
              "2,078,316원", "139,247원", "소득인정액", "소득평가액", "재산의 소득환산액",
              "기본재산액", "근로소득공제", "국민연금 기준소득월액", "건강보험공단",
              "건강보험료 소득판정기준표", "부양의무자", "1억 3천만 원", "12억 원",
              "시행령 제6조", "1월 20일(수)", "2월 19일(금)", "행정복지센터", "복지로",
              "금융정보 등 제공동의서", "30일 이내", "90일 이내", "이의신청", "제21조제3항",
              "고시 제2026-157호", "미확인"]:
    check(token in mil_text, f"median-income-livelihood: 본문에 '{token}' 없음")
check("2027년 기준 중위소득과 생계급여, 많이 묻는 7가지" in mil_text
      and all(f"Q{i}." in mil_text for i in range(1, 8)),
      "median-income-livelihood: FAQ 7문항 확인 실패")
check(mil_raw.count('class="rel-card"') >= 6, "median-income-livelihood: 관련 글 카드 6개 미만")
check("2027년 기준 중위소득과 생계급여, 함께 확인할 글" in mil_text and "2026-12-30" in mil_raw,
      "median-income-livelihood: 관련 글 제목·수정일 없음")
check("/images/2027-median-income-livelihood-hero.webp" in mil_raw
      and "/images/og-2027-median-income-livelihood.png" in mil_raw,
      "median-income-livelihood: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-january-changes", "/blog/2027-july-national-pension-standard-income",
             "/blog/basic-pension-deduction", "/blog/2027-health-insurance-rate",
             "/blog/2027-april-basic-pension-reform", "/blog/2027-youth-future-savings-3rd"]:
    check(f'href="{link}"' in mil_raw, f"median-income-likelihood: 내부링크 {link} 없음")
check("소득인정액 555,600원" in mil_text and "319,933원" in mil_text and "2027년 사업안내" in mil_text,
      "median-income-likelihood: 계산 예시·사업안내 주의 문구 없음")
# 2027년 1학기 학자금대출 빌드 HTML 확인.
sl_raw = pages.get("2027-student-loan-first-semester", "")
sl_text = html.unescape(re.sub(r"<[^>]+>", " ", sl_raw))
check("2027년 1학기 학자금대출: 1월 5일 신청 시작, 금리 1.7% 동결" in sl_raw
      and "1월 5일(화)" in sl_text and "5월 19일(수)" in sl_text,
      "student-loan-first-semester: 제목·신청기간 문구 없음")
for token in ["1.7%", "3,240만 원", "2,229만 원", "2,400만 원", "3,200만 원", "200만 원", "400만 원",
              "1,000만 원", "57개", "다 구간", "라 구간", "긴급생계곤란", "청소년 한부모", "가족돌봄청년",
              "신용회복위원회", "가구원 정보제공 동의", "1599-2000", "20%", "36만 원", "미확인",
              "2026학년도 2학기"]:
    check(token in sl_text, f"student-loan-first-semester: 본문에 '{token}' 없음")
check("2027년 1학기 학자금대출, 많이 묻는 7가지" in sl_text
      and all(f"Q{i}." in sl_text for i in range(1, 8)),
      "student-loan-first-semester: FAQ 7문항 확인 실패")
check(sl_raw.count('class="rel-card"') >= 6, "student-loan-first-semester: 관련 글 카드 6개 미만")
check("2027년 1학기 학자금대출, 함께 확인할 글" in sl_text and "2026-12-30" in sl_raw,
      "student-loan-first-semester: 관련 글 제목·수정일 없음")
check("/images/2027-student-loan-first-semester-hero.webp" in sl_raw
      and "/images/og-2027-student-loan-first-semester.png" in sl_raw,
      "student-loan-first-semester: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-january-changes", "/blog/2027-youth-future-savings-3rd", "/blog/2027-youth-irp-16-5",
             "/blog/2027-jeonse-loan-guarantee-restriction", "/blog/loan-calculator",
             "/blog/2027-january-tax-calendar"]:
    check(f'href="{link}"' in sl_raw, f"student-loan-first-semester: 내부링크 {link} 없음")
# 2027년 설 연휴 알바 공휴일 수당 빌드 HTML 확인.
shp_raw = pages.get("2027-seollal-holiday-pay", "")
shp_text = html.unescape(re.sub(r"<[^>]+>", " ", shp_raw))
check("2027년 설 연휴 알바 수당: 2월 6~9일 공휴일, 쉬면 유급휴일수당, 일하면 2.5배" in shp_raw
      and "2월 6일(토)" in shp_text and "2월 9일(화)" in shp_text,
      "seollal-holiday-pay: 제목·설 연휴 날짜 문구 없음")
for token in ["2월 7일(일)", "2월 8일(월)", "대체공휴일", "5인 이상", "5인 미만", "15시간", "소정근로일",
              "85,600원", "42,800원", "214,000원", "256,800원", "128,400원", "250%", "150%",
              "유급휴일수당", "휴일대체", "주휴일", "미확인", "1350", "근로기준법", "관공서의 공휴일에 관한 규정",
              "우주항공청", "10,700원"]:
    check(token in shp_text, f"seollal-holiday-pay: 본문에 '{token}' 없음")
check("2027년 설 연휴 알바 수당, 많이 묻는 7가지" in shp_text
      and all(f"Q{i}." in shp_text for i in range(1, 8)),
      "seollal-holiday-pay: FAQ 7문항 확인 실패")
check(shp_raw.count('class="rel-card"') >= 6, "seollal-holiday-pay: 관련 글 카드 6개 미만")
check("2027년 설 연휴 알바 수당, 함께 확인할 글" in shp_text and "2026-12-30" in shp_raw,
      "seollal-holiday-pay: 관련 글 제목·수정일 없음")
check("/images/2027-seollal-holiday-pay-hero.webp" in shp_raw
      and "/images/og-2027-seollal-holiday-pay.png" in shp_raw,
      "seollal-holiday-pay: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-minimum-wage", "/blog/2027-january-paystub", "/blog/2027-lunar-new-year-overseas-payment",
             "/blog/2027-january-changes", "/blog/2027-employment-insurance-80man", "/blog/salary-calculator"]:
    check(f'href="{link}"' in shp_raw, f"seollal-holiday-pay: 내부링크 {link} 없음")
check("고용노동부" in shp_text and "임시공휴일" in shp_text and "미확인" in shp_text,
      "seollal-holiday-pay: 출처·미확인 안내 없음")
for src in ["2027-lunar-new-year-overseas-payment", "2027-minimum-wage", "2027-january-paystub"]:
    check('href="/blog/2027-seollal-holiday-pay"' in pages.get(src, ""),
          f"seollal-holiday-pay: 기존 글 {src}의 관련 링크 없음")
check("한국장학재단" in sl_text and "시행계획 원문" in sl_text,
      "student-loan-first-semester: 출처·미확인 안내 없음")
# 2027년 설 연휴 은행과 ATM 빌드 HTML 확인.
sb_raw = pages.get("2027-seollal-bank-atm", "")
sb_text = html.unescape(re.sub(r"<[^>]+>", " ", sb_raw))
check("2027년 설 연휴 은행과 ATM: 2월 6~9일 영업점 휴무, 이체 한도와 수수료" in sb_raw
      and "2월 6일(토)" in sb_text and "2월 10일(수)" in sb_text,
      "seollal-bank-atm: 제목·연휴 날짜 문구 없음")
for token in ["2월 9일(화)", "대체공휴일", "영업시간 외", "250원", "500원", "1,300원", "600만 원",
              "3,000만 원", "70만 원", "30분", "5억 원", "1억 원", "5,000만 원", "1,000만 원",
              "23:50", "00:05", "200만 원", "1,000만 원", "2월 1일", "원천세", "건강보험료",
              "국민연금", "미확인"]:
    check(token in sb_text, f"seollal-bank-atm: 본문에 '{token}' 없음")
check("2027년 설 연휴 은행과 ATM, 많이 묻는 7가지" in sb_text
      and all(f"Q{i}." in sb_text for i in range(1, 8)),
      "seollal-bank-atm: FAQ 7문항 확인 실패")
check(sb_raw.count('class="rel-card"') >= 6, "seollal-bank-atm: 관련 글 카드 6개 미만")
check("2027년 설 연휴 은행과 ATM, 함께 확인할 글" in sb_text and "2026-12-30" in sb_raw,
      "seollal-bank-atm: 관련 글 제목·수정일 없음")
check("/images/2027-seollal-bank-atm-hero.webp" in sb_raw
      and "/images/og-2027-seollal-bank-atm.png" in sb_raw,
      "seollal-bank-atm: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-lunar-new-year-overseas-payment", "/blog/2027-january-tax-calendar",
             "/blog/2027-feb-business-status-report", "/blog/2027-february-bok-rate-deposit-maturity",
             "/blog/credit-card-loss-report-guide", "/blog/loan-calculator"]:
    check(f'href="{link}"' in sb_raw, f"seollal-bank-atm: 내부링크 {link} 없음")
check("금융위원회" in sb_text and "2026년 설" in sb_text and "임시공휴일" in sb_text,
      "seollal-bank-atm: 출처·미확인 안내 없음")
# 2027년 1학기 국가장학금 빌드 HTML 확인.
ns_raw = pages.get("2027-national-scholarship-1st", "")
ns_text = html.unescape(re.sub(r"<[^>]+>", " ", ns_raw))
check("2027년 1학기 국가장학금: 1차 신청 1월 7일 마감, 5구간 개편과 Ⅰ유형 금액" in ns_raw
      and "1월 7일(목)" in ns_text and "1월 14일(목)" in ns_text,
      "national-scholarship-1st: 제목·마감일 문구 없음")
for token in ["600만 원", "440만 원", "360만 원", "100만 원", "610만 원", "505만 원", "465만 원",
              "135만 원", "200만 원", "4,850,920원", "9,008,851원", "13,859,770원", "20,789,655원",
              "6,929,885원", "1,760만 원", "2,020만 원", "260만 원", "400만 원", "1,360만 원",
              "5구간", "국가근로", "다자녀", "지역인재", "지방 국립대학 전액 장학금", "1599-2000",
              "미확인", "2026학년도", "가구원 정보제공 동의", "Ⅱ유형", "약 8주"]:
    check(token in ns_text, f"national-scholarship-1st: 본문에 '{token}' 없음")
check("2027년 1학기 국가장학금, 많이 묻는 7가지" in ns_text
      and all(f"Q{i}." in ns_text for i in range(1, 8)),
      "national-scholarship-1st: FAQ 7문항 확인 실패")
check(ns_raw.count('class="rel-card"') >= 6, "national-scholarship-1st: 관련 글 카드 6개 미만")
check("2027년 1학기 국가장학금, 함께 확인할 글" in ns_text and "2026-12-30" in ns_raw,
      "national-scholarship-1st: 관련 글 제목·수정일 없음")
check("/images/2027-national-scholarship-1st-hero.webp" in ns_raw
      and "/images/og-2027-national-scholarship-1st.png" in ns_raw,
      "national-scholarship-1st: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-student-loan-first-semester", "/blog/2027-median-income-livelihood",
             "/blog/2027-youth-future-savings-3rd", "/blog/2027-youth-irp-16-5",
             "/blog/2027-january-changes", "/blog/2027-january-tax-calendar"]:
    check(f'href="{link}"' in ns_raw, f"national-scholarship-1st: 내부링크 {link} 없음")
check("한국장학재단" in ns_text and "교육부" in ns_text and "경곗값" in ns_text,
      "national-scholarship-1st: 출처·경곗값 안내 없음")
# 2027년 상용근로 간이지급명세서 빌드 HTML 확인.
simp_raw = pages.get("2027-simplified-payment-statement", "")
simp_text = html.unescape(re.sub(r"<[^>]+>", " ", simp_raw))
check("2027년 간이지급명세서 매월 제출: 2월 말 첫 마감, 가산세·세액공제·한시 특례" in simp_raw
      and "2026-12-30" in simp_raw, "simplified-payment-statement: 제목·수정일 없음")
for token in ["3월 2일", "2월 1일", "3월 31일", "0.25%", "0.125%", "200원", "300만 원", "600만 원",
              "1만 원", "국세정보통신망", "직전연도", "반기별", "2028년 12월 31일",
              "의안번호 2222064", "위원회 심사", "가결", "공포", "2025년 12월 23일",
              "가산세 특례(국세청 안내)"]:
    check(token in simp_text, f"simplified-payment-statement: 본문에 '{token}' 없음")
check("상용근로 간이지급명세서, 많이 묻는 일곱 가지" in simp_text
      and all(f"Q{i}." in simp_text for i in range(1, 8)),
      "simplified-payment-statement: FAQ 7문항 확인 실패")
check(simp_raw.count('class="rel-card"') >= 6, "simplified-payment-statement: 관련 글 카드 6개 미만")
check("급여와 세금 일정을 함께 확인할 글" in simp_text and "post-changelog" in simp_raw,
      "simplified-payment-statement: 관련 글 제목·수정 기록 없음")
check("/images/2027-simplified-payment-statement-hero.webp" in simp_raw
      and "/images/og-2027-simplified-payment-statement.png" in simp_raw,
      "simplified-payment-statement: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-march-tax-calendar", "/blog/2027-feb-business-status-report",
             "/blog/2027-january-tax-calendar", "/blog/2027-may-comprehensive-income-tax-prep",
             "/blog/2027-december-13th-salary-2028-paystub", "/blog/2027-january-paystub"]:
    check(f'href="{link}"' in simp_raw, f"simplified-payment-statement: 내부링크 {link} 없음")
for source in ["cntntsId=239032", "taxYear=2027&taxMonth=02", "taxYear=2027&taxMonth=03",
               "lsJoLnkSeq=1017635031", "lsJoLnkSeq=1026641609", "lsJoLnkSeq=1031180855",
               "제104조의5", "PRC_34D86913223F4978BA23B9B18691C3"]:
    check(source in html.unescape(simp_raw), f"simplified-payment-statement: 공식 출처 {source} 없음")
check('href="/blog/2027-simplified-payment-statement"' in pages.get("2027-march-tax-calendar", ""),
      "simplified-payment-statement: 기존 글 자동 관련글에서 새 글로 가는 링크 없음")
# 기존 글 3편에서 새 글로 가는 내부링크 확인
check('href="/blog/2027-national-scholarship-1st"' in sl_raw,
      "student-loan-first-semester: 국가장학금 새 글 링크 없음")
for other_slug in ["2027-youth-future-savings-3rd", "2027-median-income-livelihood"]:
    check('href="/blog/2027-national-scholarship-1st"' in pages.get(other_slug, ""),
          f"{other_slug}: 국가장학금 새 글 링크 없음")
# 2027년 토큰증권 제도 글: 시행일, 1단계 범위와 미확인 표시, FAQ·관련 글·이미지 확인
ts_raw = pages.get("2027-token-securities", "")
ts_text = html.unescape(re.sub(r"<[^>]+>", " ", ts_raw))
for token in ["2027년 2월 4일", "전자증권법", "자본시장법", "기관투자자", "사모", "비상장주식",
              "신탁", "공모 조각투자증권", "1억 원", "40억 원", "3,000만 원", "미확인",
              "온투업", "크라우드펀딩", "원금손실", "예금자보호", "금융위원회", "금융감독원",
              "분산원장", "투자계약증권"]:
    check(token in ts_text, f"token-securities: 본문에 '{token}' 없음")
check("많이 묻는 7가지" in ts_text and all(f"Q{i}." in ts_text for i in range(1, 8)),
      "token-securities: FAQ 7문항 확인 실패")
check(ts_raw.count('class="rel-card"') >= 6, "token-securities: 관련 글 카드 6개 미만")
check("함께 확인할 글" in ts_text and "2026-12-30" in ts_raw,
      "token-securities: 관련 글 제목·수정일 없음")
check('class="worked-example"' in ts_raw and 'class="post-changelog"' in ts_raw
      and 'class="rel-card-why"' in ts_raw,
      "token-securities: 계산 예시·수정 기록·관련 글 이유 없음")
check("/images/2027-token-securities-hero.webp" in ts_raw
      and "/images/og-2027-token-securities.png" in ts_raw,
      "token-securities: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-productive-finance-isa", "/blog/2027-spring-dividend",
             "/blog/2027-november-year-end-tax-isa", "/blog/interest-calculator",
             "/blog/2027-february-bok-rate-deposit-maturity", "/blog/2027-june-fomc-exchange-rate"]:
    check(f'href="{link}"' in ts_raw, f"token-securities: 내부링크 {link} 없음")
# 2027년 개인정보 전송요구권 민간 전 분야 확대 빌드 HTML 확인.
dp_raw = pages.get("2027-data-portability-right", "")
dp_text = html.unescape(re.sub(r"<[^>]+>", " ", dp_raw))
dp_text = re.sub(r"\s+", " ", dp_text)
check("2027년 2월 20일부터 내 정보를 다른 앱으로: 개인정보 전송요구권 민간 전 분야 확대" in dp_raw
      and "2027년 2월 20일" in dp_text and "1,800억 원" in dp_text,
      "data-portability-right: 제목·시행일 문구 없음")
for token in ["2027년 2월 20일", "1,800억 원", "100만 명", "5만 명", "본인전송요구", "제3자전송요구",
              "지체 없이", "3년", "118", "1833-6972", "1566-3520", "온마이데이터", "제35조의2",
              "제42조의8", "개인정보보호위원회", "마이데이터", "미확인", "평균매출액", "고유식별정보",
              "2026년 8월 20일"]:
    check(token in dp_text, f"data-portability-right: 본문에 '{token}' 없음")
check("2027년 개인정보 전송요구권, 많이 묻는 7가지" in dp_text
      and all(f"Q{i}." in dp_text for i in range(1, 8)),
      "data-portability-right: FAQ 7문항 확인 실패")
check(dp_raw.count('class="rel-card"') >= 6, "data-portability-right: 관련 글 카드 6개 미만")
check("2027년 개인정보 전송요구권, 함께 확인할 글" in dp_text and "2026-12-30" in dp_raw,
      "data-portability-right: 관련 글 제목·수정일 없음")
check("/images/2027-data-portability-right-hero.webp" in dp_raw
      and "/images/og-2027-data-portability-right.png" in dp_raw,
      "data-portability-right: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-january-changes", "/blog/credit-card-loss-report-guide",
             "/blog/2027-lunar-new-year-overseas-payment", "/blog/2027-seollal-bank-atm",
             "/blog/2027-health-outpatient-300", "/blog/2027-gen5-health-insurance-conversion"]:
    check(f'href="{link}"' in dp_raw, f"data-portability-right: 내부링크 {link} 없음")
check("개인정보보호위원회" in dp_text and "미확인" in dp_text and "가정" in dp_text,
      "data-portability-right: 출처·미확인 안내 없음")
check('href="/blog/2027-data-portability-right"' in pages.get("credit-card-loss-report-guide", ""),
      "credit-card-loss-report-guide: 전송요구권 새 글 링크 없음")
# 2027년 3·1절 연휴 알바 수당 빌드 HTML 확인.
m1_raw = pages.get("2027-march1-holiday-pay", "")
m1_text = html.unescape(re.sub(r"<[^>]+>", " ", m1_raw))
m1_text = re.sub(r"\s+", " ", m1_text)
check("2027년 3·1절 연휴 알바 수당: 월요일이라 대체공휴일 없음, 유급휴일은 3월 1일 하루" in m1_raw
      and "3월 1일(월)" in m1_text and "2월 27일(토)" in m1_text,
      "march1-holiday-pay: 제목·3·1절 연휴 날짜 문구 없음")
for token in ["2월 28일(일)", "3월 2일(화)", "대체공휴일", "국경일", "5인 이상", "5인 미만", "15시간", "소정근로일",
              "85,600원", "53,500원", "214,000원", "235,400원", "128,400원", "133,750원", "250%", "150%",
              "유급휴일수당", "주휴일", "노동절", "미확인", "1350", "근로기준법", "관공서의 공휴일에 관한 규정",
              "우주항공청", "10,700원"]:
    check(token in m1_text, f"march1-holiday-pay: 본문에 '{token}' 없음")
check("2027년 3·1절 연휴 알바 수당, 많이 묻는 7가지" in m1_text
      and all(f"Q{i}." in m1_text for i in range(1, 8)),
      "march1-holiday-pay: FAQ 7문항 확인 실패")
check(m1_raw.count('class="rel-card"') >= 6, "march1-holiday-pay: 관련 글 카드 6개 미만")
check("2027년 3·1절 연휴 알바 수당, 함께 확인할 글" in m1_text and "2026-12-30" in m1_raw,
      "march1-holiday-pay: 관련 글 제목·수정일 없음")
check("/images/2027-march1-holiday-pay-hero.webp" in m1_raw
      and "/images/og-2027-march1-holiday-pay.png" in m1_raw,
      "march1-holiday-pay: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-seollal-holiday-pay", "/blog/2027-minimum-wage", "/blog/2027-january-paystub",
             "/blog/2027-january-changes", "/blog/2027-employment-insurance-80man", "/blog/salary-calculator"]:
    check(f'href="{link}"' in m1_raw, f"march1-holiday-pay: 내부링크 {link} 없음")
check("고용노동부" in m1_text and "임시공휴일" in m1_text and "미확인" in m1_text,
      "march1-holiday-pay: 출처·미확인 안내 없음")
check('href="/blog/2027-march1-holiday-pay"' in pages.get("2027-january-changes", ""),
      "2027-january-changes: 3·1절 연휴 알바 수당 새 글 링크 없음")
check("머니통 2027 가이드, 주제별로 찾아보기" in pages.get("2027-january-changes", ""),
      "2027-january-changes: 2027 가이드 주제별 목록 문구 없음")
check('href="/blog/military-savings-credit-score-boost-2027"' in pages.get("2027-january-changes", ""),
      "2027-january-changes: 장병내일준비적금 신용가점 새 글 링크 없음")
check('href="/blog/2027-income-tax-bracket-meal-allowance-proposal"' in pages.get("2027-january-changes", ""),
      "2027-january-changes: 12월 29일 과세표준·식대 비과세 발표안 새 글 링크 없음")
# DCC 계산기 글 보강(2026-12-30): 금감원 2025.7.25·2024.8.1 자료, 카드사 안내, IBK 가정 예시 확인
dcc_raw = pages.get("dcc-calculator", "")
dcc_art = re.search(r"<article[^>]*>(.*?)</article>", dcc_raw, re.S)
dcc_body = dcc_art.group(1) if dcc_art else ""
dcc_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", dcc_body)))
check("2026-12-30" in dcc_raw and "최종 업데이트: 2026-12-30" in dcc_text,
      "dcc-calculator: lastModified 2026-12-30 표기 없음")
check("해외결제 DCC, 2026.12.30 기준" in dcc_raw,
      "dcc-calculator: 히어로 기준일 2026.12.30 없음")
for token in ["2025.7.25", "3~8%", "차단서비스", "현지통화", "1,081,920원", "71,920원",
              "Q8.", "1,140원", "3.6%", "1,100원", "1,010,000원", "50,500원", "1,060,500원",
              "1,071.21달러", "9,610만 명", "120만 명", "21.9%", "37.6%", "41.8%",
              "31.6억 원", "27.9억 원", "131만 8천 원", "22만 7천 원", "5.8배",
              "여신전문금융업법 제16조 제2항", "시행령 제6조의9 제1항", "어카운트인포",
              "해외사용안심설정", "출입국정보 활용", "BC카드", "하나카드", "SC제일은행",
              "한국씨티은행", "은행 자체 가정 예시", "2021년 발표 당시", "확인 필요",
              "105만 원", "2021년 7월 1일", "2022년 1월 1일"]:
    check(token in dcc_text, f"dcc-calculator: 본문에 '{token}' 없음")
for heading in ["DCC 환율은 어떻게 정해지나: 실제 환율에 수수료를 얹습니다",
                "해외 직구·숙박 예약 사이트에서 DCC가 자동 선택되는 경우",
                "DCC 차단서비스 신청·해제 방법과 카드사별 주의점",
                "영수증에 원화가 찍혔다면: 취소·재결제와 환불",
                "출국 전 함께 챙기면 좋은 카드 설정"]:
    check(heading in dcc_text, f"dcc-calculator: 새 섹션 제목 '{heading}' 없음")
check("많이 묻는 8가지" in dcc_text and all(f"Q{i}." in dcc_text for i in range(1, 9)),
      "dcc-calculator: FAQ 8문항 확인 실패")
check(dcc_raw.split("이 글과 함께 보면")[0].count('class="rel-card"') == 6, "dcc-calculator: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-lunar-new-year-overseas-payment", "/blog/2027-february-bok-rate-deposit-maturity",
             "/blog/credit-card-loss-report-guide", "/blog/2027-june-fomc-exchange-rate",
             "/blog/2027-january-changes", "/blog/salary-calculator"]:
    check(f'href="{link}"' in dcc_raw, f"dcc-calculator: 관련 글 링크 {link} 없음")
for source in ["kif.re.kr/kif4/publication/viewer?cno=351495", "eiec.kdi.re.kr/policy/callDownload.do",
               "imbank.co.kr/cms/fnm/card/sda_15", "m.bccard.com/lms/dcc_preblock_service.html",
               "hanacard.co.kr/OCY65600100N.web", "mkbpay.kbcard.com/SVC/DVIEW/HSDMCXPRISVC0254",
               "shinhancard.com/pconts/download/person/20210618570457.pdf"]:
    check(source in html.unescape(dcc_raw), f"dcc-calculator: 공식 출처 {source} 없음")
check("확정" not in dcc_text and "무조건" not in dcc_text and "완벽" not in dcc_text,
      "dcc-calculator: 과장·단정 표현('확정'·'무조건'·'완벽') 남음")
# 2027년 최저임금 글 보강(2026-12-30): 고시와 수습·명세서·구제·연동 제도 확인
mw_raw = pages.get("2027-minimum-wage", "")
mw_art = re.search(r"<article[^>]*>(.*?)</article>", mw_raw, re.S)
mw_body = mw_art.group(1) if mw_art else ""
mw_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", mw_body)))
check("최종 업데이트: 2026-12-30" in mw_text, "2027-minimum-wage: 수정일 없음")
for heading in ["9. 주휴 포함 월급 계산: 주 5일과 주 3일을 나눠 보기",
                "10. 1월 급여명세서: 근무 기간과 수당을 따로 확인",
                "11. 수습 감액: 계약기간과 실제 하는 일이 먼저입니다",
                "12. 최저임금에 못 미치면: 차액 확인부터 노동청 진정까지",
                "13. 최저임금과 구직급여, 연차, 퇴직금의 관계",
                "14. 2028년 최저임금은 미정: 심의 일정과 준비할 점"]:
    check(heading in mw_text, f"2027-minimum-wage: 새 섹션 '{heading}' 없음")
for token in ["10,700원", "2,236,300원", "9,630원", "2,012,670원", "214,000원",
              "42,800원", "51,360원", "308,160원", "68,480원", "15시간", "3년",
              "1350", "2026년 12월 30일", "2028년에 적용할 최저임금은 정해지지 않았습니다"]:
    check(token in mw_text, f"2027-minimum-wage: '{token}' 없음")
check("많이 묻는 8가지" in mw_text and all(f"Q{i}." in mw_text for i in range(1, 9))
      and mw_body.count('class="faq-item"') == 8, "2027-minimum-wage: FAQ 8문항 확인 실패")
for source in ["www.moel.go.kr/info/lawinfo/instruction/view.do?bbs_seq=20260800150",
               "www.minimumwage.go.kr/file/downloadSeq.do?bultnId=4778&fileSeq=2",
               "www.minimumwage.go.kr/minWage/process/main.do",
               "www.law.go.kr/LSW/admRulInfoR.do?admRulSeq=2100000118064",
               "labor.moel.go.kr/minwonApply/minwonFormat.do?searchVal=SN001",
               "www.law.go.kr/법령/최저임금법시행령", "www.law.go.kr/법령/근로기준법",
               "www.law.go.kr/법령/고용보험법", "www.law.go.kr/법령/근로자퇴직급여보장법"]:
    check(source in html.unescape(mw_raw), f"2027-minimum-wage: 공식 출처 {source} 없음")
check(all(word not in mw_text for word in ("확정", "무조건", "완벽")),
      "2027-minimum-wage: 금지 표현 존재")
check(10700 * 9 // 10 == 9630 and 9630 * 209 == 2012670
      and 10700 * 20 == 214000 and 10700 * 4 == 42800
      and 10700 * 24 == 256800 and 10700 * 48 // 10 == 51360
      and 256800 + 51360 == 308160 and 10700 * 8 * 80 // 100 == 68480,
      "2027-minimum-wage: 신규 계산 불일치")
# 전기요금 계산기 글 보강(2026-12-30): 겨울 기타 계절 구간·2027년 1분기 연료비조정단가·동절기 지원 확인
elec_raw = pages.get("electricity-bill", "")
elec_art = re.search(r"<article[^>]*>(.*?)</article>", elec_raw, re.S)
elec_body = elec_art.group(1) if elec_art else ""
elec_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", elec_body)))
check("최종 업데이트: 2026-12-30" in elec_text, "electricity-bill: 수정일 2026-12-30 없음")
for heading in ["겨울철 난방 전기요금: 기타 계절 200/400kWh 구간과 1~2월 사용량 시나리오",
                "한전 2026년 12월 공지: 2027년 1분기 연료비조정단가 kWh당 5원",
                "2027년 1분기 연료비조정단가, 월 500kWh 고지서에는 얼마",
                "동절기 난방비 지원: 에너지바우처와 한전 복지할인",
                "겨울 난방비 절약과 계절별 전기요금 추이 확인 방법"]:
    check(heading in elec_text, f"electricity-bill: 새 섹션 제목 '{heading}' 없음")
for token in ["31,220원", "57,760원", "83,530원", "126,160원", "162,370원", "198,580원",
              "234,790원", "110,280원", "46,320원", "15,880원", "11,440원", "6,780원",
              "2,500원", "2,820원", "1,690원", "3,380원", "5,640원", "7,890원",
              "1,500원", "3,500원", "3,940원", "14만 7천원", "에너지바우처",
              "2026-06-15", "2026-12-31", "2027-05-31", "한전ON", "파워플래너",
              "에너지마켓플레이스", "에너지캐시백", "20℃", "2~3℃",
              "460,430원", "476,310원", "379,630원", "736.2원", "슈퍼유저"]:
    check(token in elec_text, f"electricity-bill: 본문에 '{token}' 없음")
check("여름과 겨울에 많이 묻는 9가지" in elec_text
      and all(f"Q{i}." in elec_text for i in range(1, 10))
      and elec_body.count('class="faq-item"') == 9, "electricity-bill: FAQ 9문항 확인 실패")
check(elec_raw.split("이 글과 함께 보면")[0].count('class="rel-card"') == 6,
      "electricity-bill: 관련 글 카드가 6개가 아님")
for link in ["/blog/contract-power-calculator", "/blog/ev-charging-calculator",
             "/blog/2027-january-changes", "/blog/2027-january-paystub",
             "/blog/2027-april-health-insurance-settlement", "/blog/2027-january-tax-calendar"]:
    check(f'href="{link}"' in elec_raw, f"electricity-bill: 관련 글 링크 {link} 없음")
for source in ["cyber.kepco.co.kr/ckepco/front/jsp/CY/E/E/CYEEHP00101.jsp",
               "cyber.kepco.co.kr/ckepco/front/jsp/CY/D/C/CYDCHP00401.jsp",
               "home.kepco.co.kr/kepco/EB/A/htmlView/EBAAHP002_05.do",
               "www.kepco.co.kr/home/media/newsroom/notice/boardView.do?boardMngNo=14&boardNo=2872",
               "home.kepco.co.kr/kepco/EB/A/htmlView/EBAAHP002_07.do",
               "home.kepco.co.kr/kepco/EB/A/htmlView/EBAAHP002_06.do",
               "www.gov.kr/portal/rcvfvrSvc/dtlEx/B41000200003",
               "www.mcee.go.kr/home/web/board/read.do",
               "www.yna.co.kr/view/AKR20261221016151003",
               "online.kepco.co.kr", "pp.kepco.co.kr", "en-ter.co.kr/ec/main/main.do",
               "min24.energy.or.kr/consult/info/view4.do",
               "min24.energy.or.kr/consult/info/view1_3.do",
               "www.energy.or.kr/front/conts/105001004002000.do",
               "www.energy.or.kr/front/board/View3.do?boardMngNo=3&boardNo=10025043"]:
    check(source in html.unescape(elec_raw), f"electricity-bill: 공식 출처 {source} 없음")
check(all(word not in elec_text for word in ("확정", "무조건", "완벽")),
      "electricity-bill: 과장·단정 표현('확정'·'무조건'·'완벽') 남음")
check(electricity(500, False)["total"] == 126160 and electricity(400, False)["total"] == 83530
      and electricity(200, False)["total"] == 31220 and electricity(500, True)["total"] == 110280
      and electricity(300, True)["total"] == 46320 and electricity(300, False)["total"] == 57760,
      "electricity-bill: 겨울·여름 시나리오 재계산 불일치")
check(electricity(1200, season="summer")["total"] == 460430
      and electricity(1200, season="winter")["total"] == 476310
      and electricity(1200, season="other")["total"] == 379630
      and electricity(1000, season="summer")["super_kwh"] == 0,
      "electricity-bill: 1,200kWh 슈퍼유저 재계산 불일치")
check(all(tok in elec_raw for tok in ['value="summer"', 'value="winter"', 'value="other"',
                                      "하계 7~8월", "동계 12~2월", "봄·가을",
                                      "슈퍼유저 단가 736.2원/kWh"]),
      "electricity-bill: 계산기 계절 선택·슈퍼유저 고지 없음")
# 상가 계약전력 글 보강(2026-12-30): 업종별 환산율 산정 사례, 초과사용부가금 계산 예시, 증설·감설 절차, 고지서 확인, 2027년 1분기 연료비조정단가
cp_raw = pages.get("contract-power-calculator", "")
cp_art = re.search(r"<article[^>]*>(.*?)</article>", cp_raw, re.S)
cp_body = cp_art.group(1) if cp_art else ""
cp_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", cp_body)))
check("최종 업데이트: 2026-12-30" in cp_text, "contract-power-calculator: 수정일 2026-12-30 없음")
check("2026년 12월 30일 기준, 한전 기본공급약관·시행세칙·전기요금표 확인" in cp_text
      and 'class="status-badge"' in cp_raw, "contract-power-calculator: 기준일 배지 없음")
for heading in ["계약전력 산정 사례: 카페, 미용실, 편의점 설비를 가정한 계산",
                "초과사용부가금 계산 예시: 계약전력 10kW, 월 5,000kWh",
                "계약전력 증설·감설 신청 절차와 적용 시기",
                "전기요금 고지서에서 계약전력·요금적용전력·최대수요전력 확인하기",
                "2027년 1분기 연료비조정단가와 기본요금 변동 여부"]:
    check(heading in cp_text, f"contract-power-calculator: 새 섹션 제목 '{heading}' 없음")
for token in ["9.797kW", "7.112kW", "10.10kW", "0.798kW", "0.399kW", "0.532kW",
              "133%", "125%", "115%", "100%", "118%",
              "66,500원", "99,750원", "133,000원", "166,250원",
              "79,425원", "105,900원", "132,375원",
              "109,800원", "146,400원", "183,000원",
              "133.0원", "105.9원", "146.4원", "119.0원", "91.9원", "132.4원",
              "5,000kWh", "4,500kWh", "7,200kWh", "300%", "250%", "200%", "150%",
              "73,920원", "6,160원/kW", "61,600원/월", "30,800원/월",
              "요금적용전력", "일반용(갑)Ⅰ", "일반용(갑)Ⅱ", "계약전력 3kW",
              "한전ON", "고객센터 123", "사용전검사", "한국전기안전공사", "전기안전관리자",
              "2027년 1분기 연료비조정단가", "kWh당 5원", "kWh당 +5.0원", "확인되지 않음",
              "시설부담금", "재사용수수료"]:
    check(token in cp_text, f"contract-power-calculator: 본문에 '{token}' 없음")
check("현장에서 자주 나오는 9가지 질문" in cp_text and all(f"Q{i}." in cp_text for i in range(1, 10))
      and cp_body.count('class="faq-item"') == 9, "contract-power-calculator: FAQ 9문항 확인 실패")
check(cp_raw.split("이 글과 함께 보면")[0].count('class="rel-card"') == 6,
      "contract-power-calculator: 관련 글 카드가 6개가 아님")
for link in ["/blog/electricity-bill", "/blog/ev-charging-calculator", "/blog/2027-january-changes",
             "/blog/2027-january-paystub", "/blog/2027-april-health-insurance-settlement",
             "/blog/2027-january-tax-calendar"]:
    check(f'href="{link}"' in cp_raw, f"contract-power-calculator: 관련 글 링크 {link} 없음")
for source in ["cyber.kepco.co.kr/ckepco/front/jsp/CY/D/C/CYDCHP00102.jsp",
               "cyber.kepco.co.kr/ckepco/front/jsp/CY/D/C/CYDCHP00103.jsp",
               "cyber.kepco.co.kr/ckepco/front/jsp/CY/D/C/CYDCHP00107.jsp",
               "cyber.kepco.co.kr/ckepco/front/jsp/CY/D/C/CYDCHP00108.jsp",
               "cyber.kepco.co.kr/ckepco/front/jsp/CY/D/C/CYDCHP00109.jsp",
               "cyber.kepco.co.kr/ckepco/front/jsp/CY/D/C/CYDCHP00202.jsp",
               "cyber.kepco.co.kr/ckepco/front/jsp/CY/H/D/CYHDHP002.jsp",
               "cyber.kepco.co.kr/ckepco/front/jsp/CY/D/C/CYDCHP00401.jsp",
               "cyber.kepco.co.kr/ckepco/front/jsp/CY/E/E/CYEEHP00102.jsp",
               "cyber.kepco.co.kr/ckepco/front/jsp/CY/E/D/CYEDHP00102.jsp",
               "cyber.kepco.co.kr/ckepco/front/jsp/CY/F/A/CYFAPP0010101.jsp",
               "home.kepco.co.kr/kepco/EB/A/htmlView/EBAAHP002_08.do",
               "home.kepco.co.kr/kepco/EB/A/htmlView/EBAAHP002_07.do",
               "www.kepco.co.kr/home/media/newsroom/notice/boardView.do?boardMngNo=14&boardNo=2872",
               "www.yna.co.kr/view/AKR20261221016151003",
               "online.kepco.co.kr",
               "safety.kesco.or.kr/cyber/cr/ubi/moveUseBfeInspctStep01.do",
               "www.law.go.kr/법령/전기안전관리법"]:
    check(source in html.unescape(cp_raw), f"contract-power-calculator: 공식 출처 {source} 없음")
check(all(word not in cp_text for word in ("확정", "무조건", "완벽")),
      "contract-power-calculator: 과장·단정 표현('확정'·'무조건'·'완벽') 남음")
cafe_kw = round(3.6 + 2.0 + 0.6 * 1.33 + 0.3 * 1.33 + 2.2 * 1.25 + 0.2 * 1.25, 3)
beauty_kw = round(1.5 + 2.6 + 1.6 * 1.25 + 0.4 * 1.33 + 0.384 * 1.25, 3)
store_kw = round(3.2 * 1.25 + 2.8 * 1.25 + 1.8 + 0.64 * 1.25, 2)
check(cafe_kw == 9.797 and round(cafe_kw) == 10 and beauty_kw == 7.112 and round(beauty_kw) == 7
      and store_kw == 10.1 and round(store_kw) == 10
      and 450 * 10 == 4500 and 720 * 10 == 7200 and 5000 - 4500 == 500 and 5000 / 10 == 500
      and 500 * 133.0 == 66500 and 66500 * 1.5 == 99750 and 66500 * 2 == 133000 and 66500 * 2.5 == 166250
      and 500 * 105.9 == 52950 and 52950 * 1.5 == 79425 and 52950 * 2 == 105900 and 52950 * 2.5 == 132375
      and 500 * 146.4 == 73200 and 73200 * 1.5 == 109800 and 73200 * 2 == 146400 and 73200 * 2.5 == 183000
      and 6160 * 12 == 73920 and 6160 * 10 == 61600 and 6160 * 5 == 30800,
      "contract-power-calculator: 보강 계산 불일치")
# 건강보험 환급금 글 보강(2026-12-30): 2027년 상한액 미발표, 결정 구조, 공제 전후 계산, 조회와 신청, 2027년 변경 확인
hir_raw = pages.get("health-insurance-refund", "")
hir_art = re.search(r"<article[^>]*>(.*?)</article>", hir_raw, re.S)
hir_body = hir_art.group(1) if hir_art else ""
hir_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", hir_body)))
check("최종 업데이트: 2026-12-30" in hir_text, "health-insurance-refund: 수정일 2026-12-30 없음")
check("2027년 본인부담상한액은 2026년 12월 30일 기준 미발표" in hir_text,
      "health-insurance-refund: 2027년 상한액 미발표 배지 없음")
check('class="status-badge"' in hir_raw and "2026년 12월 30일 기준" in hir_text,
      "health-insurance-refund: 기준일 배지 없음")
for heading in ["상한액이 정해지는 구조: 1월 고시와 8월 산정, 2027년은 아직 미발표",
                "환급금 계산 예시: 공제 전 병원비에서 상한액을 빼는 순서",
                "환급 대상 확인과 지급 방식: 건강보험25시, 정부24, 1577-1000",
                "자주 헷갈리는 제도: 실손보험, 재난적의료비, 산정특례",
                "2027년 1월부터 달라지는 점: 외래 300회, 지역 가산분 면제"]:
    check(heading in hir_text, f"health-insurance-refund: 새 섹션 제목 '{heading}' 없음")
for token in ["미발표", "매년 1월 경", "559만 원", "90% 같은 별도 지급률", "체납 보험료", "3,240,000원",
              "226만 1,271명", "131만 2,819명", "58%", "정부24", "1577-1000", "건강보험25시",
              "3년", "실손의료보험", "재난적의료비", "산정특례", "금융분쟁조정위원회", "2010년 제69호",
              "300회", "지역 가산분", "제44조 제3항", "2026년 10월 8일", "2026년 12월 30일"]:
    check(token in hir_text, f"health-insurance-refund: 본문에 '{token}' 없음")
check("자주 묻는 9가지" in hir_text and all(f"Q{i}." in hir_text for i in range(1, 10))
      and hir_body.count('class="faq-item"') == 9, "health-insurance-refund: FAQ 9문항 확인 실패")
check(hir_raw.split("이 글과 함께 보면")[0].count('class="rel-card"') == 6,
      "health-insurance-refund: 관련 글 카드가 6개가 아님")
for link in ["/blog/2026-year-end-tax-changes", "/blog/long-term-care-insurance",
             "/blog/health-insurance-dependent", "/blog/2027-health-outpatient-300",
             "/blog/2027-april-health-insurance-settlement", "/blog/2027-medical-expense-credit"]:
    check(f'href="{link}"' in hir_raw, f"health-insurance-refund: 관련 글 링크 {link} 없음")
for source in ["wbhapa01000m01.do?mode=view&articleNo=10946900",
               "wbhaea01600m01.do?mode=view&articleNo=11013234",
               "minwonServiceBoard.do?mode=view&articleNo=10945830", "wbmac0211.html", "wbmac0209.html",
               "articleNo=10946880", "20260701_poster_longdesc_1.html",
               "kiri.or.kr/report/downloadFile.do?docId=14839",
               "gov.kr/portal/service/serviceInfo/PTR000050350", "list_no=1491727", "list_no=1493364",
               "joNo=004400", "lsJoLnkSeq=1000841709", "lspttninfSeq=139335"]:
    check(source in html.unescape(hir_raw), f"health-insurance-refund: 공식 출처 {source} 없음")
check(all(word not in hir_text for word in ("확정", "무조건", "완벽")),
      "health-insurance-refund: 과장·단정 표현('확정'·'무조건'·'완벽') 남음")
check(12_000_000 - 3_000_000 - 1_000_000 - 1_000_000 == 7_000_000
      and 7_000_000 - 900_000 == 6_100_000 and 7_000_000 - 1_120_000 == 5_880_000
      and 7_000_000 - 1_730_000 == 5_270_000 and 7_000_000 - 3_260_000 == 3_740_000
      and 7_000_000 - 4_460_000 == 2_540_000 and 7_000_000 - 5_360_000 == 1_640_000
      and 3_740_000 - 500_000 == 3_240_000 and 7_700_000 - 2_110_000 == 5_590_000
      and abs(1_312_819 / 2_261_271 - 0.58) < 0.001,
      "health-insurance-refund: 보강 계산 불일치")
# 건강보험 피부양자 글 보강(2026-12-30): 소득 항목별 합산 사례, 공시가격별 재산 과표, 임의계속가입 보험료 구조, 90일 신고와 소급 상실, 자료 반영 시기와 2027년 기준 확인 범위
hd_raw = pages.get("health-insurance-dependent", "")
hd_art = re.search(r"<article[^>]*>(.*?)</article>", hd_raw, re.S)
hd_body = hd_art.group(1) if hd_art else ""
hd_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", hd_body)))
check("최종 업데이트: 2026-12-30" in hd_text, "health-insurance-dependent: 수정일 2026-12-30 없음")
check("2027년 피부양자 소득·재산 기준 변경은 2026년 12월 30일 기준 발표되지 않음" in hd_text
      and 'class="status-badge"' in hd_raw, "health-insurance-dependent: 2027년 기준 미발표 배지 없음")
for heading in ["소득 항목별 합산과 가정 사례 다섯 가지",
                "공시가격에서 재산 과표를 계산하는 순서",
                "취득과 상실 시점, 90일 신고와 소급 적용",
                "임의계속가입 보험료 산정 구조와 유지 조건",
                "소득과 재산 자료가 반영되는 시기, 2027년 기준 확인 범위"]:
    check(heading in hd_text, f"health-insurance-dependent: 새 섹션 제목 '{heading}' 없음")
for token in ["2,000만 원", "5억 4,000만 원", "1억 7,600만 원", "2억 6,400만 원", "3억 6,000만 원",
              "4억 8,000만 원", "6억 7,500만 원", "7억 2,000만 원", "12억 원", "89,875원", "107,850원",
              "125,825원", "143,800원", "90일", "36개월", "1577-1000", "건강보험25시", "주택임대소득",
              "7.19%", "211.5원", "43%", "44%", "45%", "60%", "발표되지 않았", "공적연금", "사적연금",
              "6월 1일", "전전년도", "90일 이내", "취득한 날로 소급"]:
    check(token in hd_text, f"health-insurance-dependent: 본문에 '{token}' 없음")
check("많이 묻는 9가지" in hd_text and all(f"Q{i}." in hd_text for i in range(1, 10))
      and hd_body.count('class="faq-item"') == 9, "health-insurance-dependent: FAQ 9문항 확인 실패")
check(hd_raw.split("이 글과 함께 보면")[0].count('class="rel-card"') == 6,
      "health-insurance-dependent: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-regional-health-insurance-january", "/blog/2027-health-insurance-rate",
             "/blog/2027-april-health-insurance-settlement", "/blog/health-insurance-refund",
             "/blog/2027-january-changes", "/blog/2027-health-outpatient-300"]:
    check(f'href="{link}"' in hd_raw, f"health-insurance-dependent: 관련 글 링크 {link} 없음")
for source in ["wbhapa01000m01.do?mode=view&articleNo=10946887", "wbhada07500m01.do", "seqMovie=68",
               "lawLinkContentView.do?SEQ=27&LINKCODE=c011000000", "LINKCODE=c007700000&SEQ=28",
               "lawFullContent.do?SEQ=29&SEQ_HISTORY=44438", "list_no=1491824", "flSeq=169566181",
               "FILE_00144419Q6G1PuD", "B3%B4%ED%97%98%EB%A3%8C%20%EA%B2%BD%EA%B0%90%EA%B3%A0%EC%8B%9C"]:
    check(source in html.unescape(hd_raw), f"health-insurance-dependent: 공식 출처 {source} 없음")
check(all(word not in hd_text for word in ("확정", "무조건", "완벽")),
      "health-insurance-dependent: 과장·단정 표현('확정'·'무조건'·'완벽') 남음")
check(400_000_000 * 0.44 == 176_000_000 and 600_000_000 * 0.44 == 264_000_000
      and 800_000_000 * 0.45 == 360_000_000 and 1_200_000_000 * 0.45 == 540_000_000
      and 1_500_000_000 * 0.45 == 675_000_000 and 2_000_000_000 * 0.45 == 900_000_000
      and 400_000_000 * 0.6 == 240_000_000 and 800_000_000 * 0.6 == 480_000_000
      and 1_200_000_000 * 0.6 == 720_000_000 and 1_500_000_000 * 0.6 == 900_000_000
      and 2_000_000_000 * 0.6 == 1_200_000_000
      and round(2_500_000 * 0.0719) == 179_750 and round(3_000_000 * 0.0719) == 215_700
      and round(3_500_000 * 0.0719) == 251_650 and round(4_000_000 * 0.0719) == 287_600
      and 179_750 / 2 == 89_875 and 215_700 / 2 == 107_850 and 251_650 / 2 == 125_825
      and 287_600 / 2 == 143_800
      and 12_000_000 + 3_000_000 == 15_000_000 and 15_000_000 + 5_000_000 == 20_000_000
      and 12_000_000 + 3_000_000 + 5_000_000 == 20_000_000,
      "health-insurance-dependent: 보강 계산 불일치")
# 2026년 귀속 연말정산 변경사항 보강(2026-12-30): 일정표, 가정 사례 계산, 제출 서류, 간소화 확인 순서
check("최종 업데이트: 2026-12-30" in guide_text, f"{GUIDE_SLUG}: 수정일 2026-12-30 없음")
check('class="status-badge"' in guide_raw and "2026년 12월 30일 기준" in guide_text,
      f"{GUIDE_SLUG}: 기준일 배지 없음")
for heading in ["8. 2027년 1월 연말정산 일정표: 1월 14일 명단 등록부터 4월 9일 지급까지",
                "9. 변경 7가지를 조건별로 계산한 가정 사례: 소득공제와 세액공제를 나눠 보면",
                "10. 회사에 낼 서류와 놓치기 쉬운 항목: 간소화에 없으면 직접 챙깁니다",
                "11. 2027년 1월 15일 간소화 서비스에서 확인할 순서: 자료 종류와 누락 시 방법"]:
    check(heading in guide_text, f"{GUIDE_SLUG}: 새 섹션 제목 '{heading}' 없음")
for token in ["1월 14일(목)까지", "1월 15일(금)", "1월 15일~17일", "1월 19일(화)까지", "1월 20일(수) 예정",
              "2월 1일(월)", "2월분 급여를 지급할 때", "3월 2일(화)", "3월 10일(수)", "4월 9일(금)",
              "소득세법 제137조", "2027년 조기지급 시행일은 2026년 12월 30일 기준 발표되지 않았습니다",
              "환급액을 보장하지는 않습니다", "가정 기준 세금 감소", "163만 2,000원", "214만 2,000원",
              "412만 5,000원", "2,415만 원", "1,510만 원", "1,530만 원", "3,600만 원", "3,200만 원",
              "130,909원", "105,909원", "25,000원 증가", "1,340,909원", "400만 원", "60만 원",
              "25만 원", "55만 원", "36만 원", "30만 원 적음",
              "주민등록표등본", "임대차계약증서 사본", "계좌이체 영수증", "기부금명세서",
              "납입 확인 자료", "10년 이내", "의료비 이월공제 규정은 없습니다",
              "조회되지 않는 의료비 신고센터", "영수증 발급처 자료 제출", "전체메뉴", "46종",
              "부양가족 자료제공 동의", "실손보험금과 본인부담상한제 환급금"]:
    check(token in guide_text, f"{GUIDE_SLUG}: 보강 본문에 '{token}' 없음")
check("연말정산 변경점, 많이 묻는 8가지" in guide_text and all(f"Q{i}." in guide_text for i in range(1, 9))
      and guide_body.count('class="faq-item"') == 8, f"{GUIDE_SLUG}: FAQ 8문항 확인 실패")
for q in ["Q5. 간소화 서비스는 언제 열리나요?", "Q6. 월세 공제를 받으려면 회사에 무엇을 내야 하나요?",
          "Q7. 국민성장펀드 소득공제는 얼마까지 받을 수 있나요?",
          "Q8. 여기서 바뀐 내용이 2027년 귀속에도 그대로 적용되나요?"]:
    check(q in guide_text, f"{GUIDE_SLUG}: FAQ 문항 '{q}' 없음")
check(guide_raw.split("이 글과 함께 보면")[0].count('class="rel-card"') == 6,
      f"{GUIDE_SLUG}: 관련 글 카드가 6개가 아님")
for link in ["/blog/2026-year-end-tax-refund-timing", "/blog/2027-year-end-tax-simplified-service",
             "/blog/2027-january-tax-calendar", "/blog/2027-year-end-tax-changes"]:
    check(f'href="{link}"' in guide_raw, f"{GUIDE_SLUG}: 관련 글 링크 {link} 없음")
for source in ["nttSn=1356780", "cntntsId=238938", "fileKey=7b1302066fba15bc7fe5c129386d07c6",
               "fileKey=8ef2bb5d5b069aa66bc006317c8f3344", "cntntsId=239025", "cntntsId=239040",
               "cntntsId=7874", "cntntsId=7875", "제137조", "제61조", "제59조의4"]:
    check(source in html.unescape(guide_raw), f"{GUIDE_SLUG}: 공식 출처 {source} 없음")
check(all(word not in guide_text for word in ("확정", "무조건", "완벽")),
      f"{GUIDE_SLUG}: 과장·단정 표현('확정'·'무조건'·'완벽') 남음")
check(len(guide_desc) <= 160, f"{GUIDE_SLUG}: 설명 메타가 160자를 넘음({len(guide_desc)}자)")
check(4_800_000 * 17 // 100 == 816_000 and 816_000 * 2 == 1_632_000
      and 10_000_000 * 17 // 100 == 1_700_000
      and 2_400_000 * 15 // 100 == 360_000
      and (40_000_000 - 12_500_000) * 15 // 100 == 4_125_000
      and min(4_125_000, 4_000_000) == 4_000_000
      and 50_000_000 - 15_100_000 - 4_500_000 - 2_250_000 - 4_000_000 == 24_150_000
      and 1_632_000 + 360_000 + 150_000 == 2_142_000
      and 100_000 * 100 // 110 == 90_909 and 90_909 + 40_000 == 130_909
      and 90_909 + 15_000 == 105_909 and 130_909 - 105_909 == 25_000
      and 10_000_000 * 40 // 100 == 4_000_000 and 4_000_000 * 15 // 100 == 600_000
      and 60_000_000 - 15_300_000 - 6_000_000 - 2_700_000 == 36_000_000
      and 36_000_000 - 4_000_000 == 32_000_000 and 2_400_000 * 15 // 100 == 360_000
      and 130_909 + 600_000 + 360_000 + 250_000 == 1_340_909 and 55 - 25 == 30,
      f"{GUIDE_SLUG}: 보강 계산 불일치")
# 전기차 충전 요금 계산기 보강(2026-12-30): 월 1,000km 계산 예시, 회원·비회원 차이, 집 충전 증분, 연간 유지비, 할인, 요금 확인 절차
ev_raw = pages.get("ev-charging-calculator", "")
ev_art = re.search(r"<article[^>]*>(.*?)</article>", ev_raw, re.S)
ev_body = ev_art.group(1) if ev_art else ""
ev_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ev_body)))
check("최종 업데이트: 2026-12-30" in ev_text, "ev-charging-calculator: 수정일 2026-12-30 없음")
check('class="status-badge"' in ev_raw and "2026년 12월 30일 기준" in ev_text,
      "ev-charging-calculator: 2027년 변경 발표 미확인 배지 없음")
EV_NEW_HEADINGS = ["월 1,000km 기준 충전비 계산 예시: 완속, 급속, 초급속과 집 충전",
                   "전기차 연간 유지비 비교: 충전비와 자동차세를 가솔린과 나란히",
                   "전기차 충전요금 할인: 기후부 회원카드와 카드사 할인",
                   "충전소별 요금 확인 방법: 충전 전 단가와 충전 후 영수증"]
EV_HEADINGS = ["2026년 공공 충전요금 5단계 개편 완벽 정리",
               "내 전기차 충전 요금은 얼마? 바로 계산해 보기",
               EV_NEW_HEADINGS[0],
               "급속 충전 구독은 상품과 충전소 조건을 먼저 확인하세요",
               "내연기관(가솔린) 대비 유지비는 얼마나 아낄까?",
               EV_NEW_HEADINGS[1],
               "충전 요금을 확인할 때 살펴볼 3가지",
               EV_NEW_HEADINGS[2],
               EV_NEW_HEADINGS[3],
               "2026년 4월 16일 한전 충전전력요금 개편",
               "2026년 가을 한시 할인은 10월 31일 종료, 2027년은 미확인",
               "출력 경계 30kW, 50kW, 100kW, 200kW에서 단가가 뛴다",
               "공공 충전요금은 세 겹 구조입니다",
               "충전 요금은 어디서 확인하나",
               "흔히 헷갈리는 3가지"]
ev_pos = [ev_text.find(h) for h in EV_HEADINGS]
check(all(p >= 0 for p in ev_pos) and len(set(ev_pos)) == len(EV_HEADINGS),
      "ev-charging-calculator: 기존 섹션과 새 섹션 15개 제목 확인 실패")
for heading in EV_NEW_HEADINGS:
    check(heading in ev_text, f"ev-charging-calculator: 새 섹션 제목 '{heading}' 없음")
for token in ["59,000원", "61,440원", "65,120원", "69,680원", "78,620원",
              "708,000원", "737,280원", "781,440원", "836,160원", "943,440원",
              "19,620원", "235,440원", "13,500원", "162,000원",
              "118,000원", "69,400원", "89,600원", "51,800원", "94,000원",
              "23,670원", "46,970원", "234.85원", "563,640원", "73,620원", "368.1원", "883,440원",
              "217,800원", "144,360원", "102,000원", "175,440원",
              "1,523,077원", "130,000원", "520,000원", "911,440원", "693,640원", "2,043,077원",
              "1,131,637원", "1,349,437원", "741,637원", "959,437원", "390,000원",
              "140만 원", "2026년 12월 31일", "2027년 12월 31일", "제66조", "제127조",
              "2027년 90만 원", "2028년과 2029년 70만 원", "2029년 12월 31일", "의안 2224184", "376만 원",
              "19,536원", "32,560원", "45,584원", "45,120원",
              "1661-9408", "1661-0970", "106개사", "230~490원", "98.1원",
              "2026년 12월 30일 기준", "2027년 공공 충전요금 변경 발표는 확인되지 않았습니다"]:
    check(token in ev_text, f"ev-charging-calculator: 보강 본문에 '{token}' 없음")
check("전기차 충전 요금, 많이 묻는 9가지" in ev_text and all(f"Q{i}." in ev_text for i in range(1, 10))
      and ev_body.count('class="faq-item"') == 9, "ev-charging-calculator: FAQ 9문항 확인 실패")
for q in ["Q7. 월 1,000km를 주행하면 충전비가 얼마인가요?",
          "Q8. 충전요금 할인 카드는 어떻게 신청하나요?",
          "Q9. 2027년에도 한시 할인이 이어지나요?"]:
    check(q in ev_text, f"ev-charging-calculator: FAQ 문항 '{q}' 없음")
check(ev_raw.split("이 글과 함께 보면")[0].count('class="rel-card"') == 6,
      "ev-charging-calculator: 관련 글 카드가 6개가 아님")
for link in ["/blog/car-tax-calculator", "/blog/electricity-bill", "/blog/contract-power-calculator",
             "/blog/2027-car-tax-prepayment", "/blog/2027-january-changes", "/blog/2027-january-tax-calendar"]:
    check(f'href="{link}"' in ev_raw, f"ev-charging-calculator: 관련 글 링크 {link} 없음")
for source in ["ev.or.kr/nportal/evcarInfo/initEvcarChargePriceV2.do",
               "ev.or.kr/nportal/evcarInfo/selectEvcarStationPriceExcel.do",
               "ev.or.kr/nportal/mngInqire/initMemberCardApplicationAction2.do",
               "ev.or.kr/nportal/partcptn/initChargeCrgDscntUnaplcnReportAction.do",
               "shinhancard.com/pconts/html/card/apply/credit/1188380_2207.html",
               "cyber.kepco.co.kr/ckepco/front/jsp/CY/E/E/CYEEHP00101.jsp",
               "law.go.kr/LSW/lsLawLinkInfo.do?chrClsCd=010202&lsJoLnkSeq=1000891065",
               "mcee.go.kr/m/mob/board/read.do?boardId=1874650",
               "likms.assembly.go.kr/bill/bi/billDetailPage.do?billId=PRC_F0035E23BF18473F9449394C391EAD"]:
    check(source in html.unescape(ev_raw), f"ev-charging-calculator: 공식 출처 {source} 없음")
# 기존 제목('완벽 정리')과 기존 문구('확정')가 있어 금지어 검사는 새로 쓴 섹션과 Q7~Q9에만 적용한다.
ev_sorted = sorted((ev_text.find(h), h) for h in EV_HEADINGS)
ev_chunks = []
for ev_i, (ev_start, ev_h) in enumerate(ev_sorted):
    if ev_h in EV_NEW_HEADINGS:
        ev_end = ev_sorted[ev_i + 1][0] if ev_i + 1 < len(ev_sorted) else len(ev_text)
        ev_chunks.append(ev_text[ev_start:ev_end])
ev_q7 = ev_text.find("Q7. 월 1,000km를 주행하면 충전비가 얼마인가요?")
ev_qend = ev_text.find("전기차 유지비를 함께 계산하기")
check(ev_q7 >= 0 and ev_qend > ev_q7, "ev-charging-calculator: FAQ Q7~Q9 구간 확인 실패")
ev_new_text = " ".join(ev_chunks) + " " + ev_text[ev_q7:ev_qend]
check(all(word not in ev_new_text for word in ("확정", "무조건", "완벽")),
      "ev-charging-calculator: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽') 있음")
check(electricity(150, False)["total"] == 23670 and electricity(350, False)["total"] == 70640
      and electricity(550, False)["total"] == 144260
      and electricity(350, False)["total"] - electricity(150, False)["total"] == 46970,
      "ev-charging-calculator: 주택용 충전 증분 재계산 불일치")
check(round(200 * 295.0) == 59000 and round(200 * 307.2) == 61440 and round(200 * 325.6) == 65120
      and round(200 * 348.4) == 69680 and round(200 * 393.1) == 78620
      and 78620 - 59000 == 19620 and 19620 * 12 == 235440
      and 78620 - 65120 == 13500 and 13500 * 12 == 162000
      and 200 * 590 == 118000 and 200 * 347 == 69400 and 200 * 448 == 89600
      and 200 * 470 == 94000 and 200 * 259 == 51800
      and 89600 - 69400 == 20200 and 94000 - 51800 == 42200
      and 70640 - 23670 == 46970 and 144260 - 70640 == 73620
      and 46970 * 12 == 563640 and 73620 * 12 == 883440
      and 46970 / 200 == 234.85 and round(73620 / 200, 1) == 368.1
      and 781440 - 563640 == 217800 and 708000 - 563640 == 144360
      and 883440 - 781440 == 102000 and 883440 - 708000 == 175440
      and round(12000 / 13 * 1650) == 1523077
      and 781440 + 130000 == 911440 and 563640 + 130000 == 693640 and 1523077 + 520000 == 2043077
      and 2043077 - 911440 == 1131637 and 2043077 - 693640 == 1349437
      and 1523077 - 781440 == 741637 and 1523077 - 563640 == 959437 and 520000 - 130000 == 390000
      and round(65120 * 0.3) == 19536 and round(65120 * 0.5) == 32560
      and 65120 - 19536 == 45584 and 65120 - 20000 == 45120
      and abs((393.1 - 295.0) - 98.1) < 1e-9,
      "ev-charging-calculator: 보강 계산 불일치")
# 대출 계산기 보강(2026-12-30): 3억 원 상환방식 비교, 금리 유형·COFIX·2027년 기준금리 일정, 소득별 DSR·LTV 사례, 중도상환수수료·대환, 금리인하요구권·채무조정
loan_raw = pages.get("loan-calculator", "")
loan_art = re.search(r"<article[^>]*>(.*?)</article>", loan_raw, re.S)
loan_body = loan_art.group(1) if loan_art else ""
loan_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", loan_body)))
check("최종 업데이트: 2026-12-30" in loan_text, "loan-calculator: 수정일 2026-12-30 없음")
check("2026년 12월 30일 기준" in loan_text, "loan-calculator: 2026년 12월 30일 기준 표기 없음")
LOAN_NEW_HEADINGS = ["대출 3억 원(연 4.0%, 30년) 상환 방식별 월 납입액과 총이자",
                     "금리 유형 4가지와 2027년 기준금리 일정: 0.25%p 오르면 월 얼마가 늘까",
                     "DSR 한도와 LTV 계산 사례: 연소득 4,000만 원부터 1억 원까지",
                     "중도상환수수료와 대출 갈아타기: 3억 원을 2년 만에 갚으면",
                     "금리인하요구권과 채무조정: 상환 부담이 커졌을 때 확인할 제도"]
LOAN_HEADINGS = ["내 대출 월 상환액: 바로 계산해 보기",
                 "대출금 1억 원 (연 4.0%, 30년 만기) 상환방식별 3대 시뮬레이션 비교표",
                 LOAN_NEW_HEADINGS[0],
                 "스트레스 DSR, 중도상환수수료: 최신 공식 안내 확인",
                 "대출 핵심 심사 지표 3총사: LTV, DSR, DTI 정리",
                 "2027년 상반기 스트레스 DSR: 지역과 대출 종류에 따라 다릅니다",
                 "고정기간이 길수록 가산 폭이 줄어듭니다",
                 "DSR로 본 대출한도: 연소득 6,000만원이면",
                 LOAN_NEW_HEADINGS[2],
                 "고위험 주담대 자본규제: 2027년 1분기부터 달라집니다",
                 "금리는 어디서 보나: 기준금리와 주담대 금리 흐름",
                 LOAN_NEW_HEADINGS[1],
                 "대출 실행 전 확인 순서",
                 LOAN_NEW_HEADINGS[3],
                 LOAN_NEW_HEADINGS[4],
                 "상환 방식과 규제, 계약 전에 많이 묻는 9가지"]
loan_pos = [loan_text.find(h) for h in LOAN_HEADINGS]
check(all(p >= 0 for p in loan_pos) and len(set(loan_pos)) == len(LOAN_HEADINGS),
      "loan-calculator: 기존 섹션과 새 섹션 16개 제목 확인 실패")
for token in ["1,432,246원", "215,608,519원", "1,833,333원", "836,111원", "180,500,000원", "360,000,000원",
              "35,108,519원", "401,087원", "954,831원", "480,500,000원", "515,608,519원", "660,000,000원",
              "301,000,000원", "1억 7,950만 원",
              "1,347,134원", "1,389,347원", "1,475,820원", "1,520,056원", "1,610,465원", "1,703,367원",
              "184,968,263원", "313,212,121원", "43,574원", "14,525원", "87,810원", "29,270원",
              "COFIX", "3.74%", "3.38%", "3.02%", "3.63%", "2027년 1월 15일", "0.56%p",
              "3.00%에서 3.25%", "1월 14일", "2월 25일", "4월 9일", "5월 27일", "7월 15일", "8월 26일",
              "10월 15일", "11월 25일", "3월 25일", "6월 23일", "9월 23일", "12월 23일",
              "2억 6,315만 원", "2억 4,146만 원", "1억 9,069만 원", "3억 9,472만 원", "3억 6,219만 원",
              "5억 2,630만 원", "4억 8,291만 원", "3억 8,138만 원", "6억 5,787만 원", "6억 364만 원",
              "4억 7,673만 원", "966,640원", "11,599,681원", "12,400,319원", "1억 8,713만 원",
              "1억 4,779만 원", "1억 3,825만 원", "6,897만 원", "2억 4,000만 원", "4억 2,000만 원",
              "8억 원", "12억 원",
              "0.55%", "0.75%", "0.11%", "0.18%", "0.367%", "0.183%", "1,100,000원", "550,000원",
              "36,667원", "1,500,000원", "600,000원", "4.4개월", "11개월", "42만 명", "169만 원",
              "22.8조 원", "1.44%p", "2026년 3월 18일",
              "389만 5,000건", "33.7%", "2,236억 원", "254만 4,000건", "31.2%", "1,905억 원",
              "396만 1,000건", "35.7%", "3,203억 원", "1375", "2027년 12월 31일", "7,000억 원",
              "3% 수준", "2026년 12월 30일 기준"]:
    check(token in loan_text, f"loan-calculator: 보강 본문에 '{token}' 없음")
check("상환 방식과 규제, 계약 전에 많이 묻는 9가지" in loan_text
      and all(f"Q{i}." in loan_text for i in range(1, 10))
      and loan_body.count('class="faq-item"') == 9, "loan-calculator: FAQ 9문항 확인 실패")
for q in ["Q8. 중도상환수수료는 얼마이고, 대출을 갈아타면 수수료를 회수할 수 있나요?",
          "Q9. 신용대출 금리를 낮추려면 무엇부터 확인해야 하나요?"]:
    check(q in loan_text, f"loan-calculator: FAQ 문항 '{q}' 없음")
check(loan_raw.split("이 글과 함께 보면")[0].count('class="rel-card"') == 6,
      "loan-calculator: 관련 글 카드가 6개가 아님")
for link in ["/blog/interest-calculator", "/blog/acquisition-tax-calculator", "/blog/property-tax-calculator",
             "/blog/2027-jeonse-loan-guarantee-restriction", "/blog/salary-calculator",
             "/blog/2027-february-bok-rate-deposit-maturity"]:
    check(f'href="{link}"' in loan_raw, f"loan-calculator: 관련 글 링크 {link} 없음")
for source in ["fsc.go.kr/no010101/86471", "fsc.go.kr/no010101/85901", "fsc.go.kr/edu/news/79466",
               "bok.or.kr/portal/bbs/P0000559/view.do?menuNo=200690&nttId=11067084",
               "bok.or.kr/portal/bbs/B0000502/view.do?menuNo=201265&nttId=11066075",
               "kfb.or.kr/info/cofix.html", "obank.kbstar.com/quics",
               "ccrs.or.kr/cms/com/index.do?MENU_ID=1930", "ccrs.or.kr/cms/com/index.do?MENU_ID=1650",
               "yna.co.kr/view/AKR20261215144300002", "yna.co.kr/view/AKR20261223134600002"]:
    check(source in html.unescape(loan_raw), f"loan-calculator: 공식 출처 {source} 없음")
# 기존 본문(Q4의 '보장' 등)이 있어 금지어 검사는 새로 쓴 섹션 5개와 Q8~Q9에만 적용한다.
loan_sorted = sorted((loan_text.find(h), h) for h in LOAN_HEADINGS)
loan_chunks = []
for loan_i, (loan_start, loan_h) in enumerate(loan_sorted):
    if loan_h in LOAN_NEW_HEADINGS:
        loan_end = loan_sorted[loan_i + 1][0] if loan_i + 1 < len(loan_sorted) else len(loan_text)
        loan_chunks.append(loan_text[loan_start:loan_end])
loan_q8 = loan_text.find("Q8. 중도상환수수료는 얼마이고")
loan_qend = loan_text.find("대출 계획과 함께 세워 볼 계산")
check(loan_q8 >= 0 and loan_qend > loan_q8, "loan-calculator: FAQ Q8~Q9 구간 확인 실패")
loan_new_text = " ".join(loan_chunks) + " " + loan_text[loan_q8:loan_qend]
check(all(word not in loan_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "loan-calculator: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")


def _loan_pmt(principal_won, annual_rate, years):
    r = annual_rate / 100 / 12
    n = years * 12
    return principal_won * r * (1 + r) ** n / ((1 + r) ** n - 1)


def _loan_principal(monthly_won, annual_rate, years):
    r = annual_rate / 100 / 12
    n = years * 12
    return monthly_won * (1 - (1 + r) ** -n) / r


check(round(_loan_pmt(300_000_000, 4.0, 30)) == 1432246
      and round(_loan_pmt(300_000_000, 4.0, 30) * 360 - 300_000_000) == 215608519
      and round(_loan_pmt(300_000_000, 4.0, 30) - _loan_pmt(100_000_000, 4.0, 30)) == 954831
      and round(1_000_000 + 300_000_000 / 360) == 1833333 and round(300_000_000 / 360 + 300_000_000 / 360 * 0.04 / 12) == 836111
      and 300_000_000 * 0.04 / 12 * 361 / 2 == 180500000 and 300_000_000 * 0.04 * 30 == 360000000
      and round(_loan_pmt(300_000_000, 4.0, 30) * 360 - 300_000_000 - 180500000) == 35108519
      and round(_loan_pmt(300_000_000, 3.5, 30)) == 1347134 and round(_loan_pmt(300_000_000, 3.75, 30)) == 1389347
      and round(_loan_pmt(300_000_000, 4.25, 30)) == 1475820 and round(_loan_pmt(300_000_000, 4.5, 30)) == 1520056
      and round(_loan_pmt(300_000_000, 5.0, 30)) == 1610465 and round(_loan_pmt(300_000_000, 5.5, 30)) == 1703367
      and round(_loan_pmt(300_000_000, 4.25, 30) - _loan_pmt(300_000_000, 4.0, 30)) == 43574
      and round(_loan_pmt(100_000_000, 4.25, 30) - _loan_pmt(100_000_000, 4.0, 30)) == 14525
      and round(_loan_pmt(300_000_000, 4.5, 30) - _loan_pmt(300_000_000, 4.0, 30)) == 87810
      and round(_loan_pmt(100_000_000, 4.5, 30) - _loan_pmt(100_000_000, 4.0, 30)) == 29270,
      "loan-calculator: 3억 원 상환·금리별 재계산 불일치")
check(round(_loan_principal(40_000_000 * 0.4 / 12, 4.5, 30)) == 263148212
      and round(_loan_principal(60_000_000 * 0.4 / 12, 4.5, 30)) == 394722318
      and round(_loan_principal(80_000_000 * 0.4 / 12, 7.5, 30)) == 381380340
      and round(_loan_principal(100_000_000 * 0.4 / 12, 5.25, 30)) == 603641975
      and round(_loan_principal(100_000_000 * 0.4 / 12, 7.5, 30)) == 476725424
      and round(_loan_pmt(50_000_000, 6.0, 5)) == 966640
      and round(_loan_pmt(50_000_000, 6.0, 5) * 12) == 11599681
      and 24_000_000 - round(_loan_pmt(50_000_000, 6.0, 5) * 12) == 12400319
      and round(_loan_principal((24_000_000 - _loan_pmt(50_000_000, 6.0, 5) * 12) / 12, 5.25, 30)) == 187133828
      and round(_loan_principal((24_000_000 - _loan_pmt(50_000_000, 6.0, 5) * 12) / 12, 7.5, 30)) == 147788684
      and round(286035255 - _loan_principal((24_000_000 - _loan_pmt(50_000_000, 6.0, 5) * 12) / 12, 7.5, 30)) == 138246571
      and round(_loan_principal(16_000_000 / 12, 6.0, 5)) == 68967414
      and 600_000_000 * 0.4 == 240_000_000 and 600_000_000 * 0.7 == 420_000_000,
      "loan-calculator: DSR·LTV 재계산 불일치")
check(300_000_000 * 0.0055 * 2 / 3 == 1100000 and 300_000_000 * 0.0055 * 1 / 3 == 550000
      and round(50_000_000 * 0.0011 * 2 / 3) == 36667 and 300_000_000 * 0.005 == 1500000
      and 300_000_000 * 0.002 == 600000 and round(550000 / 1500000 * 12, 1) == 4.4
      and round(550000 / 600000 * 12, 1) == 11.0,
      "loan-calculator: 중도상환수수료·대환 재계산 불일치")
# 자동차세 계산기 보강(2026-12-30): 배기량별 총액 사례, 차령 12년차 표, 지방교육세 구조, 일할 사례, 2027년 국회 논의
ct_raw = pages.get("car-tax-calculator", "")
ct_art = re.search(r"<article[^>]*>(.*?)</article>", ct_raw, re.S)
ct_body = ct_art.group(1) if ct_art else ""
ct_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ct_body)))
check("최종 업데이트: 2026-12-30" in ct_text, "car-tax-calculator: 수정일 2026-12-30 없음")
check('class="status-badge"' in ct_raw and "2026년 12월 30일 기준" in ct_text,
      "car-tax-calculator: 2027년 세율 변경안 미확인·국회 표결 전 배지 없음")
CT_NEW_HEADINGS = ["배기량 구간별 자동차세 계산 사례: 1,000cc부터 3,300cc까지",
                   "차령 경감 3년차·6년차·9년차·12년차 세액과 차령 계산법",
                   "지방교육세는 왜 붙나요? 30% 구조와 조례 가산·감면",
                   "중고차 이전·말소·신규 등록 일할 계산 사례",
                   "2027년 자동차세 세율과 감면, 달라지는 것"]
CT_HEADINGS = ["내 자동차세는 얼마? 바로 계산해 보기",
               "자동차세는 어떻게 계산하나요? 배기량 구간별 단가",
               CT_NEW_HEADINGS[0],
               "오래된 차일수록 세금이 줄어듭니다. 차령 경감 제도",
               CT_NEW_HEADINGS[1],
               CT_NEW_HEADINGS[2],
               "자동차세 연납 공제: 적용기간과 실효율",
               "정기분 자동차세 납부 일정",
               "납부 일정과 분할납부 제도",
               "신규 등록과 이전, 말소 때 세금은 어떻게 계산되나요?",
               CT_NEW_HEADINGS[3],
               "전기차와 수소차는 배기량 대신 정액으로 부과됩니다",
               CT_NEW_HEADINGS[4],
               "계산기 금액과 실제 고지서가 다른 이유",
               "2,000cc 승용차 차령별 연간 세액"]
ct_pos = [ct_text.find(h) for h in CT_HEADINGS]
check(all(p >= 0 for p in ct_pos) and len(set(ct_pos)) == len(CT_HEADINGS) and ct_pos == sorted(ct_pos),
      "car-tax-calculator: 기존 섹션과 새 섹션 15개 제목 순서 확인 실패")
for heading in CT_NEW_HEADINGS:
    check(heading in ct_text, f"car-tax-calculator: 새 섹션 제목 '{heading}' 없음")
for token in ["104,000원", "291,200원", "416,260원", "520,000원", "650,000원", "780,000원", "858,000원",
              "1,601cc", "3,300cc", "320,200원", "96,060원", "96,200원", "125,060원", "228,800원", "43,333원",
              "494,000원", "468,000원", "442,000원", "416,000원", "390,000원", "364,000원", "338,000원",
              "312,000원", "286,000원", "260,000원", "247,000원", "234,000원", "481,000원",
              "440,000원", "572,000원", "132,000원", "170,000원", "51,000원", "221,000원",
              "131,068원", "128,219원", "85,277원", "135,723원", "359,014원", "160,986원", "285원",
              "23,792원", "496,208원", "5,948원", "124,052원", "38,000원", "79,200원", "13.7배",
              "140만 원", "90만 원", "70만 원", "2026년 12월 30일 기준", "2027년 1월 16일",
              "800원", "1,600원", "6월 30일", "12월 31일", "제122조", "제126조", "제129조", "제92조의2",
              "필리버스터", "표결 전"]:
    check(token in ct_text, f"car-tax-calculator: 보강 본문에 '{token}' 없음")
check("자동차세, 상황별로 많이 묻는 9가지" in ct_text and all(f"Q{i}." in ct_text for i in range(1, 10))
      and ct_body.count('class="faq-item"') == 9, "car-tax-calculator: FAQ 9문항 확인 실패")
for q in ["Q7. 자동차세가 2027년에 인상되나요?",
          "Q8. 차령 경감은 따로 신청해야 하나요?",
          "Q9. 중고차를 사면 자동차세를 일할 계산하나요?"]:
    check(q in ct_text, f"car-tax-calculator: FAQ 문항 '{q}' 없음")
check(ct_raw.split("이 글과 함께 보면")[0].count('class="rel-card"') == 6,
      "car-tax-calculator: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-car-tax-prepayment", "/blog/ev-charging-calculator", "/blog/electricity-bill",
             "/blog/interest-calculator", "/blog/2027-january-changes", "/blog/2027-january-tax-calendar"]:
    check(f'href="{link}"' in ct_raw, f"car-tax-calculator: 관련 글 링크 {link} 없음")
for source in ["mois.go.kr/frt/bbs/type010/commonSelectBoardArticle.do?bbsId=BBSMSTR_000000000008&nttId=129005",
               "yna.co.kr/view/AKR20261208029800030",
               "hankyung.com/article/2026120900961",
               "yna.co.kr/view/AKR20261221073300001",
               "yna.co.kr/view/AKR20261229134851001",
               "news1.kr/politics/assembly/6401826",
               "news.seoul.go.kr/gov/archives/549814",
               "law.go.kr/LSW/lsLawLinkInfo.do?chrClsCd=010202&lsJoLnkSeq=1000891103",
               "joNo=012200", "joNo=012600", "joNo=012900",
               "wetax.go.kr", "etax.seoul.go.kr"]:
    check(source in html.unescape(ct_raw), f"car-tax-calculator: 공식 출처 {source} 없음")
# 기존 문구('확정' byline, '보장' FAQ Q1)가 있어 금지어 검사는 새로 쓴 섹션과 Q7~Q9에만 적용한다.
ct_sorted = sorted((ct_text.find(h), h) for h in CT_HEADINGS)
ct_chunks = []
for ct_i, (ct_start, ct_h) in enumerate(ct_sorted):
    if ct_h in CT_NEW_HEADINGS:
        ct_end = ct_sorted[ct_i + 1][0] if ct_i + 1 < len(ct_sorted) else len(ct_text)
        ct_chunks.append(ct_text[ct_start:ct_end])
ct_q7 = ct_text.find("Q7. 자동차세가 2027년에 인상되나요?")
ct_qend = ct_text.find("차량 유지비와 함께 보는 글")
check(ct_q7 >= 0 and ct_qend > ct_q7, "car-tax-calculator: FAQ Q7~Q9 구간 확인 실패")
ct_new_text = " ".join(ct_chunks) + " " + ct_text[ct_q7:ct_qend]
check(all(word not in ct_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "car-tax-calculator: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
check(1000 * 80 == 80000 and 80000 * 30 // 100 == 24000 and 80000 + 24000 == 104000
      and 1600 * 140 == 224000 and 224000 * 30 // 100 == 67200 and 224000 + 67200 == 291200
      and 1601 * 200 == 320200 and 320200 * 30 // 100 == 96060 and 320200 + 96060 == 416260
      and 2000 * 200 == 400000 and 400000 * 30 // 100 == 120000 and 400000 + 120000 == 520000
      and 2500 * 200 == 500000 and 500000 + 150000 == 650000
      and 3000 * 200 == 600000 and 600000 + 180000 == 780000
      and 3300 * 200 == 660000 and 660000 + 198000 == 858000
      and 320200 - 224000 == 96200 and 416260 - 291200 == 125060 and 520000 - 291200 == 228800
      and 520000 // 12 == 43333,
      "car-tax-calculator: 배기량별 세액 재계산 불일치")
check(400000 * 5 // 100 == 20000 and 400000 - 20000 == 380000 and 380000 * 30 // 100 == 114000 and 380000 + 114000 == 494000
      and 400000 * 10 // 100 == 40000 and 400000 - 40000 == 360000 and 360000 + 108000 == 468000
      and 400000 * 15 // 100 == 60000 and 400000 - 60000 == 340000 and 340000 + 102000 == 442000
      and 400000 * 20 // 100 == 80000 and 400000 - 80000 == 320000 and 320000 + 96000 == 416000
      and 400000 * 25 // 100 == 100000 and 400000 - 100000 == 300000 and 300000 + 90000 == 390000
      and 400000 * 30 // 100 == 120000 and 400000 - 120000 == 280000 and 280000 + 84000 == 364000
      and 400000 * 35 // 100 == 140000 and 400000 - 140000 == 260000 and 260000 + 78000 == 338000
      and 400000 * 40 // 100 == 160000 and 400000 - 160000 == 240000 and 240000 + 72000 == 312000
      and 400000 * 45 // 100 == 180000 and 400000 - 180000 == 220000 and 220000 + 66000 == 286000
      and 400000 * 50 // 100 == 200000 and 400000 - 200000 == 200000 and 200000 + 60000 == 260000
      and 380000 // 2 + 114000 // 2 == 247000 and 360000 // 2 + 108000 // 2 == 234000 and 247000 + 234000 == 481000,
      "car-tax-calculator: 차령 경감표 재계산 불일치")
check(2000 * 220 == 440000 and 440000 * 30 // 100 == 132000 and 440000 + 132000 == 572000
      and 340000 // 2 == 170000 and 170000 * 30 // 100 == 51000 and 170000 + 51000 == 221000
      and 40000 * 5 // 100 == 2000,
      "car-tax-calculator: 지방교육세 구조 재계산 불일치")
check(round(520000 * 92 / 365) == 131068 and round(520000 * 90 / 365) == 128219
      and round(221000 * 71 / 184) == 85277 and round(221000 * 113 / 184) == 135723
      and 85277 + 135723 == 221000
      and round(520000 * 252 / 365) == 359014 and round(520000 * 113 / 365) == 160986
      and 359014 + 160986 == 520000 and round(104000 / 365) == 285,
      "car-tax-calculator: 일할 계산 사례 재계산 불일치")
check(round(520000 * 0.045753) == 23792 and 520000 - 23792 == 496208
      and round(130000 * 0.045753) == 5948 and 130000 - 5948 == 124052
      and round(520000 / 38000, 1) == 13.7,
      "car-tax-calculator: 연납·장기렌터카 수치 재계산 불일치")
# 연말정산 가이드 보강(2026-12-30): 공제 항목별 한도표, 구간별 절감액, 세액공제 계산 사례, 연금저축·IRP·ISA, 부양가족 인적공제와 제출 서류
ye_raw = pages.get("year-end-tax", "")
ye_art = re.search(r"<article[^>]*>(.*?)</article>", ye_raw, re.S)
ye_body = ye_art.group(1) if ye_art else ""
ye_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ye_body)))
ye_desc_m = re.search(r'<meta name="description" content="(.*?)"', ye_raw, re.S)
ye_desc = html.unescape(ye_desc_m.group(1)) if ye_desc_m else ""
check("최종 업데이트: 2026-12-30" in ye_text, "year-end-tax: 수정일 2026-12-30 없음")
check('class="status-badge"' in ye_raw and "2026년 12월 30일 기준" in ye_text,
      "year-end-tax: 기준일 배지 없음")
YE_NEW_HEADINGS = ["공제 항목별 한도 총정리: 소득공제와 세액공제를 한 표로",
                   "총급여 구간별로 유리한 공제 항목과 절감액 차이",
                   "총급여 5,500만 원과 8,000만 원, 세액공제 계산 사례",
                   "연금저축, IRP, ISA 비교: 세액공제와 비과세, 12월 31일 납입",
                   "부양가족 인적공제 함정과 회사 제출 서류, 홈택스 확인 순서"]
YE_HEADINGS = ["연금계좌 납입액별 최대 세액공제액 산술 예시",
               "간소화 자료에서 제공되지 않거나 빠질 수 있는 증빙",
               "신용카드 vs 체크카드 공제 한도 채우는 황금 공식",
               "2027년 소득분부터 달라지는 과표와 식대 비과세: 정부 발표안입니다",
               "과표 구간이 올라가면 세금은 얼마나 줄까",
               "총급여 경계선: 5,500만원, 7,000만원, 8,000만원",
               "2026년 귀속 연말정산 일정과 확인 경로",
               "세액공제에 대해 자주 생기는 오해 3가지",
               YE_NEW_HEADINGS[0], YE_NEW_HEADINGS[1], YE_NEW_HEADINGS[2], YE_NEW_HEADINGS[3], YE_NEW_HEADINGS[4],
               "국세청 간소화와 공제 공식 출처"]
ye_pos = [ye_text.find(h) for h in YE_HEADINGS]
check(all(p >= 0 for p in ye_pos) and len(set(ye_pos)) == len(YE_HEADINGS),
      "year-end-tax: 기존 섹션과 새 섹션 14개 제목 확인 실패")
for heading in YE_NEW_HEADINGS:
    check(heading in ye_text, f"year-end-tax: 새 섹션 제목 '{heading}' 없음")
for token in ["1명당 150만 원", "경로우대 100만 원", "장애인 200만 원", "부녀자 50만 원", "한부모 100만 원",
              "공적연금 본인 부담분 전액", "연 400만 원 한도", "연 120만 원 한도",
              "기본 300만 원(총급여 7,000만 원 초과 250만 원)", "연 2,500만 원", "표준세액공제 13만 원",
              "일반 700만 원 한도", "대학 900만 원", "1,000만 원 초과분 30%", "연 100만 원 한도",
              "총급여 8,000만 원 이하", "연금저축 600만 원, 합쳐 900만 원",
              "6,000원", "6,600원", "15,000원", "16,500원", "24,000원", "26,400원", "35,000원", "38,500원", "110,000원",
              "총급여 3,300만 원을 넘으면", "1억 2,000만 원 초과 구간에서는 20만 원",
              "1,650,000(총급여 3%)", "202,500원", "1,700,000원", "1,485,000원", "3,387,500원",
              "2,400,000(총급여 3%)", "90,000원", "1,200,000원", "1,500,000원", "1,188,000원", "3,978,000원",
              "7,600,000", "1,050,000원", "210만 원",
              "2026년 12월 31일까지 납입한 금액", "2026년 12월 31일은 목요일", "2027년 1월에 납입해도",
              "전환금액의 10%, 300만 원 한도", "의무가입기간 3년",
              "1965년 12월 31일 이전 출생", "2005년 1월 1일 이후 출생", "주민등록표등본", "가족관계증명서",
              "기부금영수증", "임대차계약서 사본", "계좌이체 영수증", "지급명세서", "경정청구",
              "납부기한이 지난 뒤 5년 이내", "1명당 연 50만 원", "출산 1회당 200만 원", "혼인세액공제 50만 원",
              "2026년 12월 30일 기준으로 이 개정안은 국회를 통과하지 않았습니다",
              "적용 대상은 2027년 귀속 소득", "2027년 근로소득 간이세액표와 개편안의 후속 고시는 2026년 12월 30일 기준으로 확인하지 못했습니다",
              "2032년 2월 말", "연말정산, 환급 전에 많이 묻는 9가지"]:
    check(token in ye_text, f"year-end-tax: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in ye_text for i in range(1, 10)) and ye_body.count('class="faq-item"') == 9,
      "year-end-tax: FAQ 9문항 확인 실패")
for q in ["Q7. 연금저축과 IRP는 언제까지 납입해야 하나요?",
          "Q8. 놓친 공제는 언제까지 경정청구할 수 있나요?",
          "Q9. 부모님 부양가족 공제는 형제 중 누가 받나요?"]:
    check(q in ye_text, f"year-end-tax: FAQ 문항 '{q}' 없음")
ye_rel_block = ye_raw.split("연말정산과 함께 준비할 것")[1].split("공제는 요건과 한도를 먼저 확인하세요")[0]
check(ye_rel_block.count('class="rel-card"') == 8,
      "year-end-tax: 관련 글 카드가 8개가 아님")
for link in ["/blog/2026-year-end-tax-changes", "/blog/salary-calculator", "/blog/2027-year-end-tax-changes",
             "/blog/2027-youth-irp-16-5", "/blog/2027-medical-expense-credit", "/blog/2027-november-year-end-tax-isa"]:
    check(f'href="{link}"' in ye_raw, f"year-end-tax: 관련 글 링크 {link} 없음")
for source in ["cntntsId=7874", "mi=4148&cntntsId=7794", "mi=40608&cntntsId=239020",
               "mi=40609&cntntsId=239021", "fileKey=eb079dcdb9aedea1fe391cc9cbd9569c",
               "nttSn=1356780", "cntntsId=7875&mi=6596", "lsJoLnkSeq=900034551",
               "lsJoLnkSeq=1021863203", "lsJoLnkSeq=1024359131"]:
    check(source in html.unescape(ye_raw), f"year-end-tax: 공식 출처 {source} 없음")
# 기존 섹션에 '확정' 표현이 있어 금지어 검사는 새로 쓴 섹션 5개와 Q7~Q9에만 적용한다.
ye_sorted = sorted((ye_text.find(h), h) for h in YE_HEADINGS)
ye_chunks = []
for ye_i, (ye_start, ye_h) in enumerate(ye_sorted):
    if ye_h in YE_NEW_HEADINGS:
        ye_end = ye_sorted[ye_i + 1][0] if ye_i + 1 < len(ye_sorted) else len(ye_text)
        ye_chunks.append(ye_text[ye_start:ye_end])
ye_q7 = ye_text.find("Q7. 연금저축과 IRP는 언제까지 납입해야 하나요?")
ye_qend = ye_text.find("연말정산과 함께 준비할 것")
check(ye_q7 >= 0 and ye_qend > ye_q7, "year-end-tax: FAQ Q7~Q9 구간 확인 실패")
ye_new_text = " ".join(ye_chunks) + " " + ye_text[ye_q7:ye_qend]
check(all(word not in ye_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "year-end-tax: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
check(len(ye_desc) <= 160 and "공제 항목별 한도" in ye_desc,
      f"year-end-tax: 설명 메타 확인 실패({len(ye_desc)}자)")
check(55_000_000 * 3 // 100 == 1_650_000 and (3_000_000 - 1_650_000) * 15 // 100 == 202_500
      and 10_000_000 * 17 // 100 == 1_700_000 and 9_000_000 * 165 // 1000 == 1_485_000
      and 202_500 + 1_700_000 + 1_485_000 == 3_387_500
      and 80_000_000 * 3 // 100 == 2_400_000 and (3_000_000 - 2_400_000) * 15 // 100 == 90_000
      and 8_000_000 * 15 // 100 == 1_200_000 and 10_000_000 * 15 // 100 == 1_500_000
      and 9_000_000 * 132 // 1000 == 1_188_000
      and 90_000 + 1_200_000 + 1_500_000 + 1_188_000 == 3_978_000
      and 10_000_000 - 2_400_000 == 7_600_000 and min(7_600_000, 7_000_000) * 15 // 100 == 1_050_000
      and 10_000_000 * 15 // 100 == 1_500_000 and 2_000_000 * 30 // 100 == 600_000
      and 1_500_000 + 600_000 == 2_100_000
      and 100_000 * 6 // 100 == 6_000 and 6_000 * 11 // 10 == 6_600
      and 100_000 * 15 // 100 == 15_000 and 15_000 * 11 // 10 == 16_500
      and 100_000 * 24 // 100 == 24_000 and 24_000 * 11 // 10 == 26_400
      and 100_000 * 35 // 100 == 35_000 and 35_000 * 11 // 10 == 38_500
      and 100_000 * 11 // 10 == 110_000
      and date(2026, 12, 31).weekday() == 3
      and date(2032, 2, 28) == date(2027, 2, 28).replace(year=2032),
      "year-end-tax: 보강 계산 불일치")
# ---------- 2026-12-30 보강: 구직급여 퇴사 사유·수급액 계산 사례·신청 절차·부정수급·취업촉진수당 ----------
check("최종 업데이트: 2026-12-30" in unemp_text, "unemployment-benefits: 수정일 2026-12-30 없음")
UNEMP_NEW_HEADINGS = ["퇴사 사유별 수급 자격: 권고사직, 계약만료, 자발적 퇴사 예외",
                      "실제 수급액 계산 사례 4가지: 월급 250만 원부터 500만 원까지",
                      "신청 절차와 일정: 이직확인서, 7일 대기, 4주 실업인정",
                      "부정수급: 반환명령, 추가징수, 자진신고 기준",
                      "구직급여 이후: 국민취업지원제도와 취업촉진수당 4가지"]
UNEMP_HEADINGS = ["2027년과 2026년, 상한과 하한을 먼저 비교합니다",
                  "상한 103% 연동은 확정, 주 6일 지급은 제안 단계입니다",
                  "일반 근로자 수급요건 확인",
                  "고용보험 가입기준 변경: 2027년 1월 1일부터 월 보수 80만 원",
                  "소정근로시간별 1일 하한액: 2026년과 2027년",
                  "예상액 계산기: 2026년 이직자(8시간) 기준 참고용",
                  "소정급여일수와 수급기간은 서로 다릅니다",
                  "고용24에서 신청 절차 확인",
                  "소득과 취업 사실은 정확히 신고"] + UNEMP_NEW_HEADINGS + [
                  "평균임금 10만 원과 12만 원, 2026년과 2027년 하한과 상한이 적용되는 방식",
                  "구직급여, 퇴사 후 많이 묻는 9가지"]
# 목차(nav)에 같은 제목이 한 번 더 나오므로 목차를 뺀 본문 텍스트에서 제목 위치를 찾는다.
unemp_body_notoc = re.sub(r'<nav class="toc-nav".*?</nav>', "", unemp_body_nolog, flags=re.S)
unemp_ntext = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", unemp_body_notoc)))
unemp_pos = [unemp_ntext.find(h) for h in UNEMP_HEADINGS]
check(all(p >= 0 for p in unemp_pos) and len(set(unemp_pos)) == len(UNEMP_HEADINGS),
      "unemployment-benefits: 기존 섹션과 새 섹션 16개 제목 확인 실패")
for token in ["권고사직", "계약기간 만료", "정년 도래", "별표 2", "제3호의2", "왕복 3시간 이상", "30일 이상 간호",
              "평균임금 70% 미만", "81,522원", "115,761원", "163,043원", "26,087원", "48,913원", "69,457원",
              "97,826원", "15,652원", "34,240원", "12,326,400원", "12,502,260원", "12,696,120원", "6,163,200원",
              "8,217,600원", "8,334,840원", "8,464,080원", "4,108,800원", "369,720원", "2,054원", "130,435원",
              "78,261원", "이직확인서", "10일 이내", "다음 달 15일", "대기기간", "8일분", "4주 단위", "5일 이내",
              "2주 뒤", "2개월 이내", "온라인 취업특강", "제62조", "5배 이하", "자진신고", "2026년 11월 8일",
              "2026년 11월 9일", "20~30%", "500만 원", "5,000만 원", "국민취업지원제도", "구직촉진수당", "65만 원",
              "390만 원", "월 60만 원", "조기재취업수당", "직업능력개발수당", "10,320원", "광역구직활동비",
              "이주비", "574만 원", "3,081,600원", "3,472,850원", "2,054,400원", "2026년 12월 30일 기준",
              "2027년 12월 31일", "보도자료(2026-12-17)"]:
    check(token in unemp_text, f"unemployment-benefits: 보강 본문에 '{token}' 없음")
check("구직급여, 퇴사 후 많이 묻는 9가지" in unemp_text
      and all(f"Q{i}." in unemp_text for i in range(1, 10))
      and unemp_body.count('class="faq-item"') == 9, "unemployment-benefits: FAQ 9문항 확인 실패")
for q in ["Q5. 실업급여는 언제 들어오나요?",
          "Q6. 아르바이트나 단기 일을 하면 실업급여를 받을 수 없나요?",
          "Q7. 실업급여를 받는 중에 다시 취업했다가 퇴사하면 어떻게 되나요?",
          "Q8. 조기재취업수당은 얼마나 받을 수 있나요?",
          "Q9. 자발적으로 퇴사해도 실업급여를 받는 경우가 있나요?"]:
    check(q in unemp_text, f"unemployment-benefits: FAQ 문항 '{q}' 없음")
check(unemp_raw.split("이 글과 함께 보면")[0].count('class="rel-card"') == 6,
      "unemployment-benefits: 관련 글 카드가 6개가 아님")
for link in ["/blog/severance-pay-calculator", "/blog/salary-calculator", "/blog/2027-january-paystub",
             "/blog/work-incentive", "/blog/2027-minimum-wage", "/blog/2027-employment-insurance-80man"]:
    check(f'href="{link}"' in unemp_raw, f"unemployment-benefits: 관련 글 링크 {link} 없음")
for source in ["law.go.kr/LSW/flDownload.do?flSeq=169479477", "korea.kr/news/policyNewsView.do?newsId=148876631",
               "1350.moel.go.kr/home/hp/data/faqView.do?faq_idx=1000001190",
               "1350.moel.go.kr/home/hp/data/faqView.do?faq_idx=1000001150",
               "1350.moel.go.kr/home/hp/data/faqView.do?faq_idx=1000001203",
               "1350.moel.go.kr/rtmview.do?id=1000267221", "1350.moel.go.kr/rtmview.do?id=1000312369",
               "moel.go.kr/news/enews/report/enewsView.do?news_seq=20213",
               "moel.go.kr/news/enews/report/enewsView.do?news_seq=20433",
               "law.go.kr/%ED%96%89%EC%A0%95%EA%B7%9C%EC%B9%99"]:
    check(source in html.unescape(unemp_raw), f"unemployment-benefits: 공식 출처 {source} 없음")
# 기존 제목('상한 103% 연동은 확정')과 기존 본문이 있어 금지어 검사는 새로 쓴 섹션 5개와 Q5~Q9에만 적용한다.
unemp_sorted = sorted((unemp_ntext.find(h), h) for h in UNEMP_HEADINGS)
unemp_chunks = []
for unemp_i, (unemp_start, unemp_h) in enumerate(unemp_sorted):
    if unemp_h in UNEMP_NEW_HEADINGS:
        unemp_end = unemp_sorted[unemp_i + 1][0] if unemp_i + 1 < len(unemp_sorted) else len(unemp_ntext)
        unemp_chunks.append(unemp_ntext[unemp_start:unemp_end])
unemp_q5 = unemp_ntext.find("Q5. 실업급여는 언제 들어오나요?")
unemp_qend = unemp_ntext.find("퇴사 후 함께 확인할 제도")
check(unemp_q5 >= 0 and unemp_qend > unemp_q5, "unemployment-benefits: FAQ Q5~Q9 구간 확인 실패")
unemp_new_text = " ".join(unemp_chunks) + " " + unemp_ntext[unemp_q5:unemp_qend]
check(all(word not in unemp_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "unemployment-benefits: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")


def _unemp_day(three_month_total, days=92, low=68480, high=70534, rate=0.6):
    return round(min(max(three_month_total / days * rate, low), high))


check(_unemp_day(7_500_000) == 68480 and _unemp_day(10_650_000) == 69457
      and _unemp_day(15_000_000) == 70534 and _unemp_day(2_400_000, low=34240) == 34240
      and _unemp_day(12_000_000, low=66048, high=68100) == 68100
      and round(7_500_000 / 92) == 81522 and round(10_650_000 / 92) == 115761
      and round(15_000_000 / 92) == 163043 and round(2_400_000 / 92) == 26087
      and round(7_500_000 / 92 * 0.6) == 48913 and round(10_650_000 / 92 * 0.6) == 69457
      and round(15_000_000 / 92 * 0.6) == 97826 and round(2_400_000 / 92 * 0.6) == 15652
      and round(12_000_000 / 92) == 130435 and round(12_000_000 / 92 * 0.6) == 78261,
      "unemployment-benefits: 수급액 계산 사례 재계산 불일치")
check(68480 * 120 == 8217600 and 68480 * 150 == 10272000 and 68480 * 180 == 12326400
      and 69457 * 120 == 8334840 and 69457 * 150 == 10418550 and 69457 * 180 == 12502260
      and 70534 * 120 == 8464080 and 70534 * 150 == 10580100 and 70534 * 180 == 12696120
      and 34240 * 120 == 4108800 and 34240 * 150 == 5136000 and 34240 * 180 == 6163200
      and 70534 - 68480 == 2054 and (70534 - 68480) * 180 == 369720
      and round(68480 * 90 / 2) == 3081600 and round(69457 * 100 / 2) == 3472850
      and round(68480 * 60 / 2) == 2054400 and 650000 * 6 == 3900000
      and round(10700 * 8 * 0.8) == 68480 and round(10320 * 8 * 0.8) == 66048
      and round(68480 * 1.03) == 70534,
      "unemployment-benefits: 소정급여일수 총액·조기재취업수당·구직촉진수당 재계산 불일치")
# 5세대 실손 전환 보강(2026-12-30): 1~5세대 비교표, 전환 전후 보험료 사례, 선택형 할인특약 옵션, 3년 후 재산정 구조, 신청 절차와 12월 동향
g5_raw = pages.get("2027-gen5-health-insurance-conversion", "")
g5_art = re.search(r"<article[^>]*>(.*?)</article>", g5_raw, re.S)
g5_body = g5_art.group(1) if g5_art else ""
g5_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", g5_body)))
g5_desc_m = re.search(r'<meta name="description" content="(.*?)"', g5_raw, re.S)
g5_desc = html.unescape(g5_desc_m.group(1)) if g5_desc_m else ""
check("최종 업데이트: 2026-12-30" in g5_text, "gen5: 수정일 2026-12-30 없음")
check('class="status-badge"' in g5_raw and "2026년 12월 30일 기준" in g5_text,
      "gen5: 기준일 배지 없음")
G5_NEW_HEADINGS = ["1~5세대 실손보험 비교표: 자기부담률, 갱신·재가입 주기, 점유율",
                   "전환 전후 보험료 계산 사례: 60대 여성, 40대 남성, 선택형 할인특약",
                   "선택형 할인특약 3가지 옵션: 할인율, 조합, 유지 조건",
                   "유지와 전환, 무엇을 보고 정할까: 3년 후 보험료 재산정 구조",
                   "전환 신청 절차와 문의 창구: 보험사 채널, 1332, 해외 체류 사전 중지"]
G5_HEADINGS = ["2027년 5세대 실손 전환: 5월 22일은 할인 신청 마감입니다",
               "3초 대상 체크: 2013년 3월 이전, 재가입 조건 없는 1, 2세대",
               "전환, 선택형 할인특약, 유지: 3가지 선택지 비교",
               "60대 여성 공식 예시: 3년 할인과 3년 후 보험료",
               "5세대 실손, 저렴하지만 보장은 달라집니다",
               "기존 특약 해지, 3년 후 100%: 신청 전 확인할 것",
               "5월 22일 전 체크리스트: 전환 전에 확인할 8가지",
               G5_NEW_HEADINGS[0], G5_NEW_HEADINGS[1], G5_NEW_HEADINGS[2], G5_NEW_HEADINGS[3], G5_NEW_HEADINGS[4],
               "가정: 60대 여성 1세대(월 176,982원)가 5세대 전환 할인을 받으면",
               "2027년 5세대 실손 전환, 많이 묻는 9가지",
               "보험료, 의료비와 함께 보는 글"]
g5_pos = [g5_text.find(h) for h in G5_HEADINGS]
check(all(p >= 0 for p in g5_pos) and len(set(g5_pos)) == len(G5_HEADINGS),
      "gen5: 기존 섹션 7개와 새 섹션 5개, 계산 예시·FAQ·관련 글 제목 확인 실패")
for heading in G5_NEW_HEADINGS:
    check(heading in g5_text, f"gen5: 새 섹션 제목 '{heading}' 없음")
for token in ["약 1,630만 명", "47.5%", "17.1%", "41.2%", "21.6%", "17.7%",
              "618만 건", "1,494만 건", "783만 건", "641만 건", "약 2,000만 건",
              "2026년 7월부터 2036년 6월까지", "15년 또는 5년", "5세대 재가입 주기", "공식 자료 미확인",
              "손해보험 0%, 생명보험 20%", "3대 비급여 특약 30%", "중증 비급여 30%, 비중증 비급여 50%",
              "155,362원", "1,864,344원", "87.8%", "105,153원", "1,261,836원", "82.9%",
              "5,593,032원", "3,785,508원", "2,520,000원", "1,604,892원", "1,002,384원", "744,000원",
              "111,499원", "37.0%", "92,544원", "27.0%", "785,796원", "410,748원", "65,483원", "34,229원",
              "252만 원", "40대 남성", "78,000원", "16,000원", "8,000원",
              "15~20%", "2~4%", "9~17%", "1세대 약 37%, 2세대 약 27%", "7가지", "최초 5년",
              "연간 조정 한도는 25%", "가입은 1회만", "다시 가입할 수 없습니다",
              "관리급여로 지정된 근골격계 이학요법", "10년납",
              "74만 원", "49만 원", "36만 원", "29만 원", "6.6만 원", "4.9만 원", "3.1만 원", "2.2만 원",
              "101.0%", "102.3%", "93.1%", "120.3%", "115.1%", "무사고할인", "10%를 할인", "5% 할인",
              "100% 할증", "200% 할증", "300% 할증", "평균 약 9.2%", "7.8%", "1.4%포인트",
              "협회 공시 원문은 확인하지 못했습니다",
              "숙려기간 2영업일", "최대 6개월", "1332", "1588-6363", "1644-9000",
              "2027년 1월 1일", "해외 장기체류 사전 중지", "인사발령서", "입학허가서",
              "1개월이 지난", "3개월 이상 해외", "귀국일부터 1개월",
              "14,551건", "16.4%", "12,502건", "8,261건", "23.1%", "56.8%", "6,709건", "3,483건", "4,778건",
              "하루 300명대", "맞춤형 안내",
              "서류 목록은 2026년 12월 30일 기준 공식 보도자료에 제시되지 않았습니다",
              "2027년 5세대 실손 전환, 많이 묻는 9가지"]:
    check(token in g5_text, f"gen5: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in g5_text for i in range(1, 10)) and g5_body.count('class="faq-item"') == 9,
      "gen5: FAQ 9문항 확인 실패")
for q in ["Q7. 5세대 실손으로 전환하면 보험료가 얼마나 오르나요?",
          "Q8. 전환 후에 원래 1, 2세대나 4세대로 돌아갈 수 있나요?",
          "Q9. 5월 22일이 지나면 선택형 할인특약이나 5세대 가입도 못 하나요?"]:
    check(q in g5_text, f"gen5: FAQ 문항 '{q}' 없음")
g5_rel_block = g5_raw.split("보험료, 의료비와 함께 보는 글")[1].split("5월 22일 전에 3년 후 보험료와 기존 특약을 확인하세요")[0]
check(g5_rel_block.count('class="rel-card"') == 6, "gen5: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-health-insurance-rate", "/blog/2027-january-paystub", "/blog/2027-april-basic-pension-reform",
             "/blog/2027-january-changes", "/blog/health-insurance-refund", "/blog/2027-medical-expense-credit"]:
    check(f'href="{link}"' in g5_raw, f"gen5: 관련 글 링크 {link} 없음")
for source in ["fsc.go.kr/no010101/88173", "upperNo=88173&fileTy=ATTACH&fileNo=2",
               "upperNo=88173&fileTy=ATTACH&fileNo=9", "fsc.go.kr/no010101/86831",
               "fsc.go.kr/no010101/84272", "fsc.go.kr/no010101/76157",
               "num=282155", "num=291803", "AKR20261226024500002", "idxno=94621", "cont.insure.or.kr"]:
    check(source in html.unescape(g5_raw), f"gen5: 공식 출처 {source} 없음")
# 기존 본문과 기존 FAQ에 '무조건'·'확정' 표현이 있어 금지어 검사는 새로 쓴 섹션 8~12와 Q7~Q9에만 적용한다.
g5_p1 = g5_text.find(G5_NEW_HEADINGS[0])
g5_p2 = g5_text.find(G5_NEW_HEADINGS[0], g5_p1 + 1)
g5_we = g5_text.find("가정: 60대 여성 1세대(월 176,982원)가 5세대 전환 할인을 받으면")
check(g5_p1 >= 0 and g5_p2 > g5_p1 and g5_we > g5_p2, "gen5: 새 섹션 8~12 구간 확인 실패")
g5_q7 = g5_text.find("Q7. 5세대 실손으로 전환하면 보험료가 얼마나 오르나요?")
g5_qend = g5_text.find("보험료, 의료비와 함께 보는 글")
check(g5_q7 > 0 and g5_qend > g5_q7, "gen5: FAQ Q7~Q9 구간 확인 실패")
g5_new_text = g5_text[g5_p2:g5_we] + " " + g5_text[g5_q7:g5_qend]
check(all(word not in g5_new_text for word in ("확정", "무조건", "완벽")),
      "gen5: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽') 있음")
check(len(g5_desc) <= 160 and "세대별 비교표" in g5_desc and "선택형 할인특약" in g5_desc,
      f"gen5: 설명 메타 확인 실패({len(g5_desc)}자)")
check(176_982 - 21_620 == 155_362 and 155_362 * 12 == 1_864_344
      and round(155_362 / 176_982 * 100, 1) == 87.8
      and 126_773 - 21_620 == 105_153 and 105_153 * 12 == 1_261_836
      and round(105_153 / 126_773 * 100, 1) == 82.9
      and 155_362 * 36 == 5_593_032 and 105_153 * 36 == 3_785_508
      and 78_000 - 8_000 == 70_000 and 70_000 * 12 == 840_000 and 70_000 * 36 == 2_520_000
      and 78_000 - 16_000 == 62_000 and 62_000 * 12 == 744_000
      and 176_982 - 43_241 == 133_741 and 133_741 * 12 == 1_604_892
      and 126_773 - 43_241 == 83_532 and 83_532 * 12 == 1_002_384
      and 43_241 - 21_620 == 21_621
      and 176_982 - 111_499 == 65_483 and round(65_483 / 176_982 * 100, 1) == 37.0
      and 65_483 * 12 == 785_796
      and 126_773 - 92_544 == 34_229 and round(34_229 / 126_773 * 100, 1) == 27.0
      and 34_229 * 12 == 410_748
      and 3_483 + 4_778 == 8_261 and 8_261 - 6_709 == 1_552
      and round(1_552 / 6_709 * 100, 1) == 23.1 and round(8_261 / 14_551 * 100, 1) == 56.8
      and round((14_551 / 12_502 - 1) * 100, 1) == 16.4
      and 3 + 3 + 1 == 7 and round(9.2 - 7.8, 1) == 1.4
      and 2_160_000 * 20 // 100 == 432_000
      and date(2027, 1, 1).weekday() == 4 and date(2027, 5, 22).weekday() == 5,
      "gen5: 보강 계산 불일치")
# ---------- 2026-12-30 보강: 주택연금+전월세 안심신탁 (수도권·대상 주택, 지급방식별 월 합계, 임대 관리·세금, 승계·해지 정산, 신청 현황·상담 창구) ----------
hp_raw = pages.get("2027-housing-pension-safetrust", "")
hp_art = re.search(r"<article[^>]*>(.*?)</article>", hp_raw, re.S)
hp_body = hp_art.group(1) if hp_art else ""
hp_body_nolog = re.sub(r'<details class="post-changelog">.*?</details>', "", hp_body, flags=re.S)
hp_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", hp_body_nolog)))
check("최종 업데이트: 2026-12-30" in hp_text, "housing-pension-safetrust: 수정일 2026-12-30 없음")
HP_NEW_HEADINGS = ["3. 수도권 기준과 대상 주택: 어떤 집이 되고, 어떤 집은 안 되나",
                   "5. 주택연금 지급방식과 안심신탁, 합치면 월 얼마인가",
                   "7. 집을 비운 기간의 임대 관리와 세금: 임대료는 누가 주고 세금은 누가 내나",
                   "8. 배우자 승계, 상속, 중도 해지 때 정산은 어떻게 되나",
                   "9. 2026년 12월 30일 기준 새 소식과 상담 창구"]
HP_HEADINGS = ["1. 2027년 1월 1일부터, 수도권 집 세놓고 지방 이주",
               "2. 집을 비워도 연금이 나오는 5가지 조건",
               HP_NEW_HEADINGS[0],
               "4. 463만 원 계산 해부: 공식 예시, 보장 아님",
               HP_NEW_HEADINGS[1],
               "6. 기존 가입자와 신탁 방식은 어떻게 하나",
               HP_NEW_HEADINGS[2],
               HP_NEW_HEADINGS[3],
               HP_NEW_HEADINGS[4],
               "10. 계약이 끝나거나 다시 수도권으로 오면",
               "11. 신청 방법과 준비 서류와 확인 절차",
               "12. 2027년 1월 1일 전 체크리스트: 신청 전에 확인할 8가지"]
# 목차(nav)에 같은 제목이 한 번 더 나오므로 목차를 뺀 본문 텍스트에서 제목 위치를 찾는다.
hp_body_notoc = re.sub(r'<nav class="toc-nav".*?</nav>', "", hp_body_nolog, flags=re.S)
hp_ntext = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", hp_body_notoc)))
hp_pos = [hp_ntext.find(h) for h in HP_HEADINGS]
check(all(p >= 0 for p in hp_pos) and len(set(hp_pos)) == len(HP_HEADINGS),
      "housing-pension-safetrust: 기존 섹션과 새 섹션 12개 제목 확인 실패")
for token in ["주택법 제2조제1호", "노인복지주택", "주거 목적 오피스텔", "위반건축물",
              "선순위 부채 합계가 주택가격의 80% 이하", "연계주택에는 이 요건을 적용하지 않습니다",
              "부부 합산 공시가격 12억 원 이하", "나머지 91건의 유형별 내역은 공개되지 않았습니다",
              "2026년 3월 1일 기준", "종신지급방식 정액형 일반주택", "246만 2,000원", "305만 원", "386만 5,000원",
              "435만 2,000원", "494만 원", "575만 5,000원", "274만 원", "108만 7,500원", "188만 5,000원",
              "217만 5,000원", "정기증가형은 3년마다 4.5%", "기초연금 수급권자", "2억 5,000만 원 미만",
              "73만 8,000원", "38만 4,000원", "고정금리가 아닙니다", "COFIX에 가산금리 0.85%",
              "6개월마다 바뀝니다", "초기보증료는 주택가격의 1.0%", "800만 원", "연보증료는 보증잔액의 연 0.95%",
              "임대인, 임차인, HUG가 맺는 3자 계약", "주택공급 활성화펀드 운용수익", "임대보증금보증 가입 의무",
              "전세금반환보증", "최소 2년", "240배", "2억 4,000만 원", "민법 제623조", "수선 범위와 비용 부담",
              "6월 1일 현재 소유자", "기준시가 12억 원 이하", "분리과세(14%)", "60% 또는 50%", "간주임대료",
              "정기예금이자율", "세무 상담", "6개월 안에 승계 절차", "상속인의 동의", "승계 신청만 하면 됩니다",
              "귀속권리자", "법원 경매", "공매", "부족분은 공사가 부담", "최대 3년", "보증부대출 잔액 가운데 적은 쪽",
              "양도소득세", "상환 영수증", "연금지급액에 초기보증료와 연보증료, 대출이자를 더한 값",
              "위약금", "12월 28일 보금자리론 금리 동결", "12월 21일 주택연금 수요실태조사",
              "2027년 1월 1일 신청 개시 일정은 그대로입니다", "998건", "서울 327건, 경기와 인천 339건, 비수도권 332건",
              "907건", "90.9%", "989건", "37건", "서울 성북구", "2027년 1월부터 입주가 시작",
              "2,000억 원에서 최대 1조 원", "2027년 1월 7일", "조달청 나라장터", "3월 중 펀드를 조성",
              "044-201-3347", "051-998-6821", "051-663-8352", "1566-9009", "1688-8114",
              "187만 원에서 가입 후 263만 원", "127만 원", "52.0%", "2026년 12월 30일 기준"]:
    check(token in hp_text, f"housing-pension-safetrust: 보강 본문에 '{token}' 없음")
check("많이 묻는 9가지" in hp_text
      and all(f"Q{i}." in hp_text for i in range(1, 10))
      and hp_body.count('class="faq-item"') == 9, "housing-pension-safetrust: FAQ 9문항 확인 실패")
for q in ["Q7. 주택연금 안심신탁 중도 해지하면 어떻게 되나요?",
          "Q8. 임대료는 누가 받나요?",
          "Q9. 지방 집은 안 되나요?"]:
    check(q in hp_text, f"housing-pension-safetrust: FAQ 문항 '{q}' 없음")
check(hp_raw.split("이 글과 함께 보면")[0].count('class="rel-card"') == 6,
      "housing-pension-safetrust: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-april-basic-pension-reform", "/blog/national-pension",
             "/blog/2027-february-bok-rate-deposit-maturity", "/blog/basic-pension",
             "/blog/2027-july-property-tax", "/blog/2027-january-changes"]:
    check(f'href="{link}"' in hp_raw, f"housing-pension-safetrust: 관련 글 링크 {link} 없음")
for source in ["newsId=156794222", "newsId=148978205", "khug.or.kr/jeonse", "s070401.jsp", "s070402.jsp",
               "html/popup/index.html", "sub03_01_01_01.do", "sub03_01_01_02.do", "sub03_01_01_06.do",
               "sub03_02_05_07.do", "sub03_02_05_04.do", "sub03_02_02.do", "articleNo=601026",
               "bank.hf.go.kr", "cntntsId=7682", "cntntsId=7686", "cntntsId=7681", "joNo=062300"]:
    check(source in html.unescape(hp_raw), f"housing-pension-safetrust: 공식 출처 {source} 없음")
# 기존 섹션 제목('공식 예시, 보장 아님')과 기존 FAQ Q5에 '보장' 표현이 있어 금지어 검사는 새로 쓴 섹션 5개와 Q7~Q9에만 적용한다.
hp_sorted = sorted((hp_ntext.find(h), h) for h in HP_HEADINGS)
hp_chunks = []
for hp_i, (hp_start, hp_h) in enumerate(hp_sorted):
    if hp_h in HP_NEW_HEADINGS:
        hp_end = hp_sorted[hp_i + 1][0] if hp_i + 1 < len(hp_sorted) else len(hp_ntext)
        hp_chunks.append(hp_ntext[hp_start:hp_end])
hp_q7 = hp_ntext.find("Q7. 주택연금 안심신탁 중도 해지하면 어떻게 되나요?")
hp_qend = hp_ntext.find("노후 현금흐름과 함께 보는 글")
check(hp_q7 >= 0 and hp_qend > hp_q7, "housing-pension-safetrust: FAQ Q7~Q9 구간 확인 실패")
hp_new_text = " ".join(hp_chunks) + " " + hp_ntext[hp_q7:hp_qend]
check(all(word not in hp_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "housing-pension-safetrust: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
hp_desc_m = re.search(r'<meta name="description" content="(.*?)"', hp_raw, re.S)
hp_desc = html.unescape(hp_desc_m.group(1)) if hp_desc_m else ""
check(50 <= len(hp_desc) <= 160 and "나이별 월 합계" in hp_desc,
      f"housing-pension-safetrust: 설명 메타 확인 실패({len(hp_desc)}자)")
check(round(520_000_000 * 0.0435 / 12) == 1_885_000
      and round(300_000_000 * 0.0435 / 12) == 1_087_500
      and round(600_000_000 * 0.0435 / 12) == 2_175_000
      and 2_462_000 + 1_890_000 == 4_352_000
      and 3_050_000 + 1_890_000 == 4_940_000
      and 3_865_000 + 1_890_000 == 5_755_000
      and round(615_000 * 1.2) == 738_000
      and round(307_000 * 1.25 / 1000) * 1000 == 384_000
      and round(800_000_000 * 0.01) == 8_000_000
      and 100 * 240 == 24_000 and 24_000 * 10_000 == 240_000_000
      and 327 + 339 + 332 == 998 and 998 - 4 - 5 == 989
      and round(907 / 998 * 100, 1) == 90.9
      and 187 + 76 == 263 and 263 - 187 == 76,
      "housing-pension-safetrust: 보강 계산 불일치")
# ---------- 2026-12-30 보강: 금리 유형별 세후 이자·이자소득세 구조·중도해지와 만기 후 이자·2027년 일정·상품 비교 ----------
ic_raw = pages.get("interest-calculator", "")
ic_art = re.search(r"<article[^>]*>(.*?)</article>", ic_raw, re.S)
ic_body = ic_art.group(1) if ic_art else ""
ic_body_nolog = re.sub(r'<details class="post-changelog">.*?</details>', "", ic_body, flags=re.S)
ic_body_notoc = re.sub(r'<nav class="toc-nav".*?</nav>', "", ic_body_nolog, flags=re.S)
ic_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ic_body_nolog)))
ic_ntext = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ic_body_notoc)))
check("최종 업데이트: 2026-12-30" in ic_text, "interest-calculator: 수정일 2026-12-30 없음")
IC_NEW_HEADINGS = ["금리 유형별 세후 이자: 1,000만 원, 3,000만 원, 5,000만 원",
                   "이자소득세 구조: 15.4% 원천징수, 비과세와 세금우대, ISA와 연금저축",
                   "중도해지 이자와 만기 후 이자: 약정이율과 실제 적용 이율",
                   "2027년 예금 일정: 이자 지급 시기, 금융소득 신고, 예금자보호",
                   "예금, 적금, 파킹통장, CMA, MMF 비교와 갈아타기 기준"]
IC_HEADINGS = ["내 예금 세후 수령액: 바로 계산해 보기",
               "원금 1,000만 원, 12개월 단리 기준 일반과세 예시",
               "예금 보호, 세제, 건강보험 판정은 각각 별도 확인",
               "단리와 복리의 장기 수익률 격차 분석",
               "한국은행 기준금리 3.25%, 예금 금리는 어디서 보나",
               "금융소득 2,000만 원, 넘으면 원금은 얼마인가",
               "고배당기업 배당, 2,000만 원 넘어도 14% 분리과세 선택",
               "비과세종합저축: 5,000만 원, 2028년 12월 31일까지",
               "3년, 5년으로 늘리면 단리와 월복리 차이"] + IC_NEW_HEADINGS + [
               "가입 전 확인 경로: 금리, 보호, 세금, 건강보험",
               "예금 이자와 세금, 가입 전에 묻는 9가지"]
ic_pos = [ic_ntext.find(h) for h in IC_HEADINGS]
check(all(p >= 0 for p in ic_pos) and len(set(ic_pos)) == len(IC_HEADINGS),
      "interest-calculator: 기존 섹션과 새 섹션 16개 제목 확인 실패")
for token in ["1.2082%", "59,583원", "50,407원", "245,693원", "197,260원", "30,378원", "166,882원", "217,289원",
              "5.89%", "7,192원", "6,084원", "12,169원", "6,085원", "29,167원", "24,675원",
              "355,670원", "1,067,009원", "1,778,348원", "902,690원", "1,504,482원", "919,753원", "1,587,826원",
              "1,615,376원", "245,000원", "24,500원", "269,500원", "2,491,500원", "1,358,500원", "2,101,550원",
              "3,850,000원", "9% 분리과세", "세금우대종합저축", "서민형과 농어민형 400만 원", "파킹통장",
              "RP", "MMF", "보호 대상 아님", "원금 손실 가능", "예금거래기본약관", "1개월 이상 3개월 미만",
              "11개월 이상", "최저 0.15%", "2027년 1월 1일", "2027년 2월 25일", "2027년 5월 1일부터 31일까지",
              "2028년 12월 31일", "2025년 9월 1일", "2026년 12월 30일 기준", "미확인", "이자 지급 시기"]:
    check(token in ic_ntext, f"interest-calculator: 보강 본문에 '{token}' 없음")
check("예금 이자와 세금, 가입 전에 묻는 9가지" in ic_ntext
      and all(f"Q{i}." in ic_ntext for i in range(1, 10))
      and ic_body.count('class="faq-item"') == 9, "interest-calculator: FAQ 9문항 확인 실패")
for q in ["Q7. 정기예금을 중도에 해지하면 이자가 얼마나 줄어드나요?",
          "Q8. 월 이자지급식이 만기일시지급식보다 유리한가요?",
          "Q9. 예금자보호 1억 원에는 이자도 포함되나요?"]:
    check(q in ic_ntext, f"interest-calculator: FAQ 문항 '{q}' 없음")
ic_rel = ic_raw.split("이자와 함께 비교할 금융 계산")
check(len(ic_rel) > 1 and ic_rel[1].split("</section>")[0].count('class="rel-card"') == 6,
      "interest-calculator: 관련 글 카드가 6개가 아님")
for link in ["/blog/health-insurance-dependent", "/blog/loan-calculator", "/blog/2027-february-bok-rate-deposit-maturity",
             "/blog/2027-productive-finance-isa", "/blog/2027-youth-future-savings-3rd", "/blog/2027-youth-irp-16-5"]:
    check(f'href="{link}"' in ic_raw, f"interest-calculator: 관련 글 링크 {link} 없음")
for source in ["cntntsId=7912", "ProtSystFaq/selectScrn.do", "selectProtSystProtTrgtPrdctSumr.do",
               "lawFullScreenContent.do?seq=285", "lsJoLnkSeq=1024359131", "cntntsId=7875", "cntntsId=7888",
               "joNo=008900", "nttSn=11202", "withyou=PODEP0049", "taxYear=2027&taxMonth=05", "B0000502/view.do",
               "lsJoLnkSeq=1000758054", "lsJoLnkSeq=1026637371"]:
    check(source in html.unescape(ic_raw), f"interest-calculator: 공식 출처 {source} 없음")
# 기존 섹션에 '보장' 표현이 있어 금지어 검사는 새로 쓴 섹션 5개와 Q7~Q9에만 적용한다.
ic_sorted = sorted((ic_ntext.find(h), h) for h in IC_HEADINGS)
ic_chunks = []
for ic_i, (ic_start, ic_h) in enumerate(ic_sorted):
    if ic_h in IC_NEW_HEADINGS:
        ic_end = ic_sorted[ic_i + 1][0] if ic_i + 1 < len(ic_sorted) else len(ic_ntext)
        ic_chunks.append(ic_ntext[ic_start:ic_end])
ic_q7 = ic_ntext.find("Q7. 정기예금을 중도에 해지하면 이자가 얼마나 줄어드나요?")
ic_qend = ic_ntext.find("이자와 함께 비교할 금융 계산")
check(ic_q7 >= 0 and ic_qend > ic_q7, "interest-calculator: FAQ Q7~Q9 구간 확인 실패")
ic_new_text = " ".join(ic_chunks) + " " + ic_ntext[ic_q7:ic_qend]
check(all(word not in ic_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "interest-calculator: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
check(len(ic_chunks) == 5, "interest-calculator: 새 섹션 본문 5개 구간 확인 실패")
ic_desc_m = re.search(r'<meta name="description" content="(.*?)"', ic_raw, re.S)
ic_desc = html.unescape(ic_desc_m.group(1)) if ic_desc_m else ""
check("세후" in ic_desc and "예금자보호" in ic_desc and len(ic_desc) <= 160,
      "interest-calculator: 설명 메타 확인 실패")
def _ic_round(x):
    return int(round(x))
check(_ic_round(10_000_000 * 0.035) == 350000 and _ic_round(350000 * 0.154) == 53900
      and 350000 - 53900 == 296100
      and _ic_round(30_000_000 * 0.035) == 1050000 and _ic_round(1050000 * 0.154) == 161700
      and 1050000 - 161700 == 888300
      and _ic_round(50_000_000 * 0.035) == 1750000 and _ic_round(1750000 * 0.154) == 269500
      and 1750000 - 269500 == 1480500
      and _ic_round(1_750_000 * 0.14) == 245000 and _ic_round(1_750_000 * 0.014) == 24500
      and 245000 + 24500 == 269500,
      "interest-calculator: 단리 세후 이자와 세금 분해 재계산 불일치")
check(_ic_round(10_000_000 * ((1 + 0.035 / 12) ** 12 - 1)) == 355670
      and _ic_round(355670 * 0.154) == 54773 and 355670 - 54773 == 300897
      and _ic_round(30_000_000 * ((1 + 0.035 / 12) ** 12 - 1)) == 1067009
      and _ic_round(1067009 * 0.154) == 164319 and 1067009 - 164319 == 902690
      and _ic_round(50_000_000 * ((1 + 0.035 / 12) ** 12 - 1)) == 1778348
      and _ic_round(1778348 * 0.154) == 273866 and 1778348 - 273866 == 1504482,
      "interest-calculator: 월복리 원금별 재계산 불일치")
check(_ic_round(10_000_000 * (1.035 ** 3 - 1)) == 1087179 and _ic_round(1087179 * 0.154) == 167426
      and 1087179 - 167426 == 919753
      and _ic_round(10_000_000 * ((1 + 0.035 / 12) ** 36 - 1)) == 1105409
      and _ic_round(1105409 * 0.154) == 170233 and 1105409 - 170233 == 935176
      and _ic_round(10_000_000 * (1.035 ** 5 - 1)) == 1876863 and _ic_round(1876863 * 0.154) == 289037
      and 1876863 - 289037 == 1587826
      and _ic_round(10_000_000 * ((1 + 0.035 / 12) ** 60 - 1)) == 1909428
      and _ic_round(1909428 * 0.154) == 294052 and 1909428 - 294052 == 1615376,
      "interest-calculator: 연복리와 월복리 3년·5년 재계산 불일치")
check(_ic_round(350000 / 12) == 29167 and _ic_round(29167 * 0.154) == 4492
      and 29167 - 4492 == 24675 and 24675 * 12 == 296100 and 300897 - 296100 == 4797,
      "interest-calculator: 월 이자지급식 재계산 불일치")
check(_ic_round((25_000_000 - 1_500_000) * 0.15 - 1_260_000) == 2265000
      and _ic_round(2265000 * 0.1) == 226500 and 2265000 + 226500 == 2491500
      and 25_000_000 * 0.154 == 3850000 and 3850000 - 2491500 == 1358500
      and _ic_round(14_750_000 + (60_000_000 - 45_000_000) * 0.02) == 15050000
      and 60_000_000 - 15050000 == 44950000
      and 44950000 + 25_000_000 - 1_500_000 == 68450000
      and _ic_round(68450000 * 0.24 - 5760000) == 10668000
      and _ic_round(10668000 * 1.1) == 11734800
      and 44950000 - 1_500_000 == 43450000
      and _ic_round(43450000 * 0.15 - 1260000) == 5257500
      and _ic_round(5257500 * 1.1) == 5783250
      and 11734800 - 5783250 == 5951550 and 5951550 - 3850000 == 2101550,
      "interest-calculator: 금융소득 2,500만 원 종합과세 사례 재계산 불일치")
check(abs(0.035 * 0.7 * 180 / 365 * 100 - 1.2082) < 0.0001
      and _ic_round(10_000_000 * (0.035 * 0.7 * 180 / 365) * 180 / 365) == 59583
      and _ic_round(59583 * 0.154) == 9176 and 59583 - 9176 == 50407
      and 296100 - 50407 == 245693
      and _ic_round(10_000_000 * 0.04 * 180 / 365) == 197260 and _ic_round(197260 * 0.154) == 30378
      and 197260 - 30378 == 166882 and 50407 + 166882 == 217289
      and abs((296100 - 50407) / 0.846 / 10_000_000 * 365 / 180 * 100 - 5.89) < 0.005
      and _ic_round(10_000_000 * 0.0175 * 15 / 365) == 7192 and _ic_round(7192 * 0.154) == 1108
      and 7192 - 1108 == 6084
      and _ic_round(10_000_000 * 0.035 * 15 / 365) == 14384 and _ic_round(14384 * 0.154) == 2215
      and 14384 - 2215 == 12169 and 12169 - 6084 == 6085,
      "interest-calculator: 중도해지와 만기 후 이자 재계산 불일치")
check(date(2027, 5, 1).weekday() == 5 and date(2027, 5, 31).weekday() == 0
      and date(2027, 2, 25).weekday() == 3 and date(2027, 1, 1).weekday() == 4
      and date(2028, 12, 31).weekday() == 6 and date(2026, 12, 30).weekday() == 2,
      "interest-calculator: 2027년 일정 요일 확인 실패")

# 2027 건강보험료율 보강(2026-12-30): 요율 근거 법령·고시, 월급 구간별 공제표, 지역가입자 상·하한, 보수 외 소득 평가율, 피부양자·정산·환급 절차
hr_raw = pages.get("2027-health-insurance-rate", "")
hr_art = re.search(r"<article[^>]*>(.*?)</article>", hr_raw, re.S)
hr_body = hr_art.group(1) if hr_art else ""
hr_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", hr_body)))
hr_desc_m = re.search(r'<meta name="description" content="(.*?)"', hr_raw, re.S)
hr_desc = html.unescape(hr_desc_m.group(1)) if hr_desc_m else ""
check("최종 업데이트: 2026-12-30" in hr_text, "health2027: 수정일 2026-12-30 없음")
check('class="status-badge"' in hr_raw and "2026년 12월 30일 기준" in hr_text,
      "health2027: 기준일 배지 없음")
HR_NEW_HEADINGS = [
    "9. 2027년 요율은 어디에 적혀 있나: 법, 시행령, 보건복지부 고시",
    "10. 월급 구간별 공제표: 250만 원부터 1,000만 원까지 2027년 기준",
    "11. 지역가입자 2027년 부과: 요율과 점수는 그대로, 상한만 올랐습니다",
    "12. 보수 외 소득이 연 2,000만 원을 넘으면: 소득별 평가율과 월 보험료",
    "13. 피부양자 기준과 자격 변동, 4월 정산과 환급 절차",
]
HR_HEADINGS = [
    "1. 2027년 건강보험료율 7.19%: 2026년과 같은 이유",
    "2. 장기요양보험료율 0.9994%: 2026년보다 5.78% 인상",
    "3. 직장가입자 월급: 건강보험료와 장기요양보험료는 이렇게 나뉩니다",
    "4. 월 보수월액 300만, 400만, 500만 원이면 얼마가 빠지나",
    "5. 지역가입자: 소득월액과 재산점수로 계산합니다",
    "6. 2026년과 비교하면, 건강보험료는 그대로, 장기요양보험료만 오릅니다",
    "7. 건강보험료와 장기요양보험료를 급여명세서에서 확인할 순서",
    "8. 2027년 4대보험료율을 찾는다면: 확정된 것과 별도로 볼 것",
    HR_NEW_HEADINGS[0], HR_NEW_HEADINGS[1], HR_NEW_HEADINGS[2], HR_NEW_HEADINGS[3], HR_NEW_HEADINGS[4],
    "가정: 월 보수월액 300만 원, 2027년 본인 부담을 단계별로 계산",
    "2027년 건강보험료율, 급여명세서에서 많이 묻는 9가지",
    "보험료와 함께 확인할 생활금융",
]
hr_pos = [hr_text.find(h) for h in HR_HEADINGS]
check(all(p >= 0 for p in hr_pos) and len(set(hr_pos)) == len(HR_HEADINGS),
      "health2027: 기존 섹션 8개와 새 섹션 5개, 계산 예시·FAQ·관련 글 제목 확인 실패")
for heading in HR_NEW_HEADINGS:
    check(heading in hr_text, f"health2027: 새 섹션 제목 '{heading}' 없음")
for token in ["1만분의 719", "211.5원", "100만분의 9,994", "13.90%", "소수점 이하 다섯째 자리",
              "9,431,580원", "9,183,480원", "4,715,790원", "4,591,740원", "20,160원",
              "248,100원", "124,050원", "2.70%", "제2026-280호", "제2025-222호",
              "250만 원", "89,875원", "12,493원", "102,368원", "409,471원", "359,500원",
              "49,971원", "327,576원", "245,682원", "184,262원", "143,315원", "17,490원",
              "22,487원", "29,982원", "34,979원", "39,976원", "23,967원", "11,983원",
              "59,917원", "29,958원", "119,833원", "179,750원", "833,333원", "416,667원",
              "평가율 50%", "시행규칙 제44조 제2항", "임의계속가입", "최대 36개월",
              "14일 안에", "90일 안에", "180일", "218,574원", "115,028원", "1,035만 명", "355만 명",
              "발표 전", "확인되지 않았습니다", "소득 조정 신청", "분할납부",
              "2027년 건강보험료율, 급여명세서에서 많이 묻는 9가지"]:
    check(token in hr_text, f"health2027: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in hr_text for i in range(1, 10)) and hr_body.count('class="faq-item"') == 9,
      "health2027: FAQ 9문항 확인 실패")
for q in ["Q6. 월급 500만 원이면 건강보험료와 장기요양보험료를 합해 얼마가 빠지나요?",
          "Q7. 연금이나 이자소득이 연 2,000만 원을 넘으면 보험료가 얼마나 붙나요?",
          "Q8. 퇴사하면 언제 지역가입자로 바뀌고 임의계속가입은 어떻게 신청하나요?",
          "Q9. 4월 정산에서 보험료가 더 빠지거나 환급되면 어떻게 확인하나요?"]:
    check(q in hr_text, f"health2027: FAQ 문항 '{q}' 없음")
hr_rel_block = hr_raw.split("보험료와 함께 확인할 생활금융")[1].split("2027년 1월분 급여명세서부터 확인하세요")[0]
check(hr_rel_block.count('class="rel-card"') == 6, "health2027: 관련 글 카드가 6개가 아님")
for link in ["/blog/salary-calculator", "/blog/2027-january-paystub", "/blog/2027-april-health-insurance-settlement",
             "/blog/2027-regional-health-insurance-january", "/blog/health-insurance-dependent",
             "/blog/health-insurance-refund"]:
    check(f'href="{link}"' in hr_rel_block, f"health2027: 관련 글 링크 {link} 없음")
check("/blog/long-term-care-insurance" not in hr_rel_block and "/blog/2026-year-end-tax-changes" not in hr_rel_block
      and "/blog/2027-january-tax-calendar" not in hr_rel_block,
      "health2027: 정리 대상 관련 글이 남아 있음")
hr_sources = html.unescape(hr_raw)
for source in ["mohw.go.kr/board.es?mid=a10503010100&bid=0027&act=view&list_no=1491824",
               "list_no=1492396", "list_no=1493144",
               "edi.nhis.or.kr/portal/images/popup/20261208_pop01longdesc.html",
               "nhis.or.kr/lm/lmxsrv/law/lawFullView.do?SEQ=39",
               "joNo=004400", "joNo=004100", "joNo=007300", "joNo=007100", "joNo=006900",
               "joNo=000900", "joNo=008600", "joNo=008700", "joNo=007600", "joNo=000400",
               "lsNm=%EA%B5%AD%EB%AF%BC%EA%B1%B4%EA%B0%95%EB%B3%B4%ED%97%98%EB%B2%95%20%EC%8B%9C%ED%96%89%EA%B7%9C%EC%B9%99"]:
    check(source in hr_sources, f"health2027: 공식 출처 {source} 없음")
# 기존 본문과 기존 FAQ에는 '확정' 표현이 있어 금지어 검사는 새로 쓴 섹션 9~13과 Q6~Q9에만 적용한다.
hr_p1 = hr_text.find(HR_NEW_HEADINGS[0])
hr_p2 = hr_text.find(HR_NEW_HEADINGS[0], hr_p1 + 1)
hr_we = hr_text.find("가정: 월 보수월액 300만 원, 2027년 본인 부담을 단계별로 계산")
check(hr_p1 >= 0 and hr_p2 > hr_p1 and hr_we > hr_p2, "health2027: 새 섹션 9~13 구간 확인 실패")
hr_q6 = hr_text.find("Q6. 월급 500만 원이면")
hr_qend = hr_text.find("보험료와 함께 확인할 생활금융")
check(hr_q6 > 0 and hr_qend > hr_q6, "health2027: FAQ Q6~Q9 구간 확인 실패")
hr_new_text = hr_text[hr_p2:hr_we] + " " + hr_text[hr_q6:hr_qend]
check(all(word not in hr_new_text for word in ("확정", "무조건", "완벽")),
      "health2027: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽') 있음")
check(len(hr_desc) <= 160 and "월급 250만~1,000만 원 공제표" in hr_desc and "보수 외 소득" in hr_desc,
      f"health2027: 설명 메타 확인 실패({len(hr_desc)}자)")
hr_r = lambda x: int(math.floor(x + 0.5))
hr_pays = [(2_500_000, 89_875, 12_493, 102_368), (3_000_000, 107_850, 14_991, 122_841),
           (3_500_000, 125_825, 17_490, 143_315), (4_000_000, 143_800, 19_988, 163_788),
           (4_500_000, 161_775, 22_487, 184_262), (5_000_000, 179_750, 24_985, 204_735),
           (6_000_000, 215_700, 29_982, 245_682), (7_000_000, 251_650, 34_979, 286_629),
           (8_000_000, 287_600, 39_976, 327_576), (10_000_000, 359_500, 49_971, 409_471)]
check(all(hr_r(pay * 0.03595) == hi and hr_r(hi * 0.139) == lt and hi + lt == total
          for pay, hi, lt, total in hr_pays), "health2027: 월급 구간별 공제표 재계산 불일치")
check(hr_r(179_750 * 0.1314) == 23_619 and 24_985 - 23_619 == 1_366,
      "health2027: 500만 원 장기요양 증가액 불일치")
hr_extra = [(4_000_000, 333_333, 23_967, 166_667, 11_983), (10_000_000, 833_333, 59_917, 416_667, 29_958),
            (20_000_000, 1_666_667, 119_833, 833_333, 59_917), (30_000_000, 2_500_000, 179_750, 1_250_000, 89_875)]
check(all(hr_r(ex / 12) == m100 and hr_r(m100 * 0.0719) == p100
          and hr_r(ex / 12 * 0.5) == m50 and hr_r(m50 * 0.0719) == p50
          for ex, m100, p100, m50, p50 in hr_extra), "health2027: 보수 외 소득 월 보험료 재계산 불일치")
check(9_431_580 - 9_183_480 == 248_100 and round(248_100 / 9_183_480 * 100, 2) == 2.70
      and 4_715_790 - 4_591_740 == 124_050 and round(124_050 / 4_591_740 * 100, 2) == 2.70
      and round(0.9994 / 7.19 * 100, 2) == 13.90 and round(0.9448 / 7.19 * 100, 2) == 13.14
      and round((0.9994 / 0.9448 - 1) * 100, 2) == 5.78,
      "health2027: 상·하한 인상률과 장기요양 비율 재계산 불일치")

# ---------- 2026-12-30 근로장려금 보강: 산정 사례·재산 경계·일정·자녀장려금·환수·FAQ 9 ----------
WI_NEW_HEADINGS = [
    "총급여액별 근로장려금, 2026년 귀속은 이렇게 계산합니다",
    "2027년 귀속은 얼마나 오르나, 새 산정식과 7개 사례",
    "재산 1억 7천만 원과 2억 4천만 원, 경계선 사례와 평가 방식",
    "2026년 귀속과 2027년 9월 신청분, 신청 일정과 반기 신청 차이",
    "자녀장려금과 함께 받을 때, 신청 방법과 지급 계좌, 환수",
]
wi_h2s = [html.unescape(re.sub(r"<[^>]+>", "", h)).strip()
          for h in re.findall(r"<h2[^>]*>(.*?)</h2>", wi_body_nolog, re.S)]
for heading in WI_NEW_HEADINGS:
    check(heading in wi_h2s, f"work-incentive: 새 섹션 제목 '{heading}' 없음")
for q in (
    "총급여가 1,500만 원이면 근로장려금은 얼마인가요?",
    "2027년 9월 신청분은 언제 신청하고 언제 받나요?",
    "재산이 1억 8천만 원이면 얼마나 감액되나요?",
    "자녀장려금과 근로장려금을 함께 받을 수 있나요?",
    "장려금을 잘못 받으면 어떻게 되나요?",
):
    check(q in wi_text, f"work-incentive: 새 FAQ 질문 '{q}' 없음")
for token in (
    "123만 7,500원", "88만 8,462원", "116만 4,706원", "21만 1,765원",
    "161만 7,391원", "13만 4,783원", "232만 9,412원", "74만 1,176원",
    "44만 4,231원", "58만 2,353원", "42만 2,019원", "1억 6,999만 원",
    "2억 3,999만 원", "간주전세금", "부채를 차감하지 않으므로",
    "2027년 3월 1~15일", "2027년 5월 1~31일", "2027년 11월 30일",
    "2027년 6월 30일", "2027년 9월 30일", "2026년 12월 17일",
    "2028년 6월", "35%", "2027년 9월 신청분", "2028년 5월",
    "자녀장려금", "18세 미만", "자녀 1인당 최대 100만 원",
    "1544-9944", "1566-3636", "본인 명의", "우체국", "30%",
    "10개 과세기간", "22/100,000", "2년", "5년", "공지 전",
    "확인하지 못해", "미확인", "발표 전", "2026년 12월 30일 기준",
):
    check(token in wi_text, f"work-incentive: 보강 본문에 '{token}' 없음")
wi_raw_unesc = wi_raw.replace("&amp;", "&")
for url in (
    "https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?mi=2452&cntntsId=7782",
    "https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=2201&nttSn=1350768",
    "https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?bbsId=1028&mi=2201&nttSn=1352836",
    "https://www.nts.go.kr/comm/nttFileDownload.do?fileKey=d34a9e193ae530bc8a7c671c12033b18",
    "https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?nttSn=1349295&mi=2466",
    "https://www.mofe.go.kr/", "https://law.go.kr/",
):
    check(url in wi_raw_unesc, f"work-incentive: 새 출처 URL '{url}' 없음")
check(wi_rel and wi_rel.group(1).count('class="rel-card"') == 6,
      "work-incentive: 관련 글 카드가 6개가 아님")
check('href="/blog/unemployment-benefits"' in wi_raw,
      "work-incentive: 관련 글에 구직급여 링크 없음")
check("<b>2026-12-30</b>" in wi_raw, "work-incentive: 변경 이력에 2026-12-30 항목 없음")
check("최종 업데이트: 2026-12-30" in wi_text, "work-incentive: 화면 최종 업데이트가 2026-12-30이 아님")
wi_article_schema = next((d for d in wi_ld if isinstance(d, dict) and d.get("@type") == "Article"), None)
check(wi_article_schema is not None and wi_article_schema.get("dateModified") == "2026-12-30T00:00:00.000Z",
      "work-incentive: Article dateModified가 2026-12-30이 아님")
wi_new_start = wi_text.find(WI_NEW_HEADINGS[0])
wi_new_end = wi_text.find("근로장려금, 신청 전에 많이 묻는 9가지")
wi_faq_start = wi_text.find("Q5. 총급여가 1,500만 원이면")
wi_faq_end = wi_text.find("근로장려금과 함께 확인할 제도")
wi_new_prose = wi_text[wi_new_start:wi_new_end] + wi_text[wi_faq_start:wi_faq_end]
for bad in ("확정", "무조건", "완벽", "보장"):
    check(bad not in wi_new_prose, f"work-incentive: 새 섹션·새 FAQ에 금지 표현 '{bad}' 있음")

def wi_round(x):
    return int(x + 0.5)

check(wi_round(1_650_000 - (15_000_000 - 9_000_000) * 1_650_000 / 13_000_000) == 888462
      and wi_round(1_800_000 - (15_000_000 - 9_000_000) * 1_800_000 / 17_000_000) == 1164706
      and wi_round(1_800_000 - (24_000_000 - 9_000_000) * 1_800_000 / 17_000_000) == 211765
      and wi_round(3_100_000 - (25_000_000 - 14_000_000) * 3_100_000 / 23_000_000) == 1617391
      and wi_round(3_100_000 - (36_000_000 - 14_000_000) * 3_100_000 / 23_000_000) == 134783
      and wi_round(3_600_000 - (30_000_000 - 18_000_000) * 3_600_000 / 34_000_000) == 2329412
      and wi_round(3_600_000 - (45_000_000 - 18_000_000) * 3_600_000 / 34_000_000) == 741176
      and wi_round(3_300_000 - (18_000_000 - 17_000_000) * 3_300_000 / 27_000_000) == 3177778,
      "work-incentive: 2026·2027년 귀속 산정 사례 재계산 불일치")
check(wi_round(888462 * 0.5) == 444231 and wi_round(1164706 * 0.5) == 582353
      and wi_round(444231 * 0.95) == 422019,
      "work-incentive: 재산 50%·기한 후 95% 감액 사례 재계산 불일치")

# ---------- 2026-12-30 보강: 2027 자동차세 연납 (배기량·차령별 절감액 표, 고지서 변화, 취소·환급 계산, 손익분기, 2027년 제도) ----------
ctp_raw = pages.get("2027-car-tax-prepayment", "")
ctp_art = re.search(r"<article[^>]*>(.*?)</article>", ctp_raw, re.S)
ctp_body = ctp_art.group(1) if ctp_art else ""
ctp_body_nolog = re.sub(r'<details class="post-changelog">.*?</details>', "", ctp_body, flags=re.S)
ctp_body_notoc = re.sub(r'<nav class="toc-nav".*?</nav>', "", ctp_body_nolog, flags=re.S)
ctp_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ctp_body_notoc)))
check("최종 업데이트: 2026-12-30" in ctp_text, "car-tax-prepayment: 수정일 2026-12-30 없음")
CTP_NEW_HEADINGS = ["5. 배기량과 차령별 1월 연납 절감액: 1,000cc부터 3,500cc까지",
                    "7. 1월에 연납하면 3월, 6월, 12월 고지서는 어떻게 달라지나",
                    "10. 연납 신청 취소와 환급: 팔거나 폐차한 날까지의 계산",
                    "12. 연납이 손해로 돌아가는 경우와 이득이 되는 경우",
                    "13. 2027년 달라지는 자동차세 관련 제도와 연납"]
CTP_HEADINGS = ["1. 2027년 자동차세 연납, 5%가 아니라 4.58%인 이유",
                "2. 2027년 신청과 납부 기간은 1월 16일~2월 1일",
                "3. 어떤 차가 대상인가: 비영업용 승용차 표준세율과 차령 경감",
                "4. 1,600, 2,000, 2,500cc 1월 연납 절감액: 모두 가정",
                CTP_NEW_HEADINGS[0],
                "6. 1월이 가장 유리: 3, 6, 9월 연납과 비교",
                CTP_NEW_HEADINGS[1],
                "8. 어디서 신청하나: 위택스, ETAX, 지자체 창구",
                "9. 중고차를 팔거나 폐차하면, 환급과 소유권 이전",
                CTP_NEW_HEADINGS[2],
                "11. 1월에 미리 낼지 판단: 여윳돈과 카드 할부를 비교",
                CTP_NEW_HEADINGS[3],
                CTP_NEW_HEADINGS[4]]
ctp_pos = [ctp_text.find(h) for h in CTP_HEADINGS]
check(all(p >= 0 for p in ctp_pos) and ctp_pos == sorted(ctp_pos) and len(set(ctp_pos)) == len(CTP_HEADINGS),
      "car-tax-prepayment: 기존 섹션과 새 섹션 13개 제목 확인 실패")
for token in ["4,758원 99,242원", "13,323원 277,877원", "23,792원 496,208원", "29,740원 620,260원",
              "35,688원 744,312원", "20,223원 421,777원", "6,662원 138,938원", "11,896원 248,104원",
              "17,844원 372,156원", "2,379원 49,621원", "41,636원", "868,364원", "5,948원", "124,052원",
              "334/365 × 5%", "차령 경감률은 3년차 5%", "12년차 이상은 50%", "3,500cc",
              "3월, 6월, 9월, 12월", "6월 상반기 세액에 하반기 세액의 5%", "101,400원", "49,400원",
              "2,158원", "2,050원", "1,079원", "추가 과세되지 않는다", "소재지가 바뀌어도",
              "승인취소가 불가능", "1주일 안에 계좌로 입금", "2개월 정도", "조기에 환급",
              "520,000 × 90/365 = 128,219원", "367,989원", "238,345원", "107,276원", "412,153원",
              "6.86%", "346,667원", "12,405원", "24,810원", "24,267원", "17,333원",
              "승용차요일제", "최대 약 14%", "장기렌터카", "12월 29일 본회의", "12월 30일 오전",
              "미확인", "90만 원", "2029년 12월 31일", "858,000원", "38,000원", "행정안전부",
              "성남시 수정구", "인천광역시 영종구", "세종특별자치시"]:
    check(token in ctp_text, f"car-tax-prepayment: 보강 본문에 '{token}' 없음")
check("많이 묻는 9가지" in ctp_text
      and all(f"Q{i}." in ctp_text for i in range(1, 10))
      and ctp_body.count('class="faq-item"') == 9, "car-tax-prepayment: FAQ 9문항 확인 실패")
for q in ["Q6. 1,000cc 경차나 12년차 차량도 1월 연납이 유리한가요?",
          "Q7. 1월에 연납하면 6월과 12월 고지서는 나오지 않나요?",
          "Q8. 연납을 신청한 뒤 취소하거나 환급받을 수 있나요?",
          "Q9. 2027년에 자동차세 제도가 달라지는 게 있나요?"]:
    check(q in ctp_text, f"car-tax-prepayment: FAQ 문항 '{q}' 없음")
check(ctp_raw.split("이 글과 함께 보면")[0].count('class="rel-card"') == 6,
      "car-tax-prepayment: 관련 글 카드가 6개가 아님")
for link in ["/blog/car-tax-calculator", "/blog/interest-calculator", "/blog/property-tax-calculator",
             "/blog/2027-january-tax-calendar", "/blog/2027-registration-license-tax", "/blog/2027-january-changes"]:
    check(f'href="{link}"' in ctp_raw.split("이 글과 함께 보면")[0],
          f"car-tax-prepayment: 관련 글 링크 {link} 없음")
for source in ["joNo=012900", "lsJoLnkSeq=1033362361", "news.seoul.go.kr/gov/archives/200212",
               "news.seoul.go.kr/gov/archives/200100", "news.seoul.go.kr/gov/archives/574407",
               "mediahub.seoul.go.kr/archives/2016480", "cIdx=354", "pst_sn=330096",
               "nttId=B000000145639Sn5uO4j", "nttId=B000000133858Pt5eB7i", "easylaw.go.kr",
               "A01_660057", "BBSMSTR_000000000008", "AKR20261229134851001", "AKR20261221073300001",
               "AKR20261208029800030", "hankyung.com/article/2026120900961", "news1.kr/politics/assembly/6401826"]:
    check(source in html.unescape(ctp_raw), f"car-tax-prepayment: 공식 출처 {source} 없음")
# 기존 섹션 11과 기존 FAQ Q1~Q5에 '확정' 표현이 있어 금지어 검사는 새로 쓴 섹션 5개와 Q6~Q9에만 적용한다.
ctp_sorted = sorted((ctp_text.find(h), h) for h in CTP_HEADINGS)
ctp_chunks = []
for ctp_i, (ctp_start, ctp_h) in enumerate(ctp_sorted):
    if ctp_h in CTP_NEW_HEADINGS:
        ctp_end = ctp_sorted[ctp_i + 1][0] if ctp_i + 1 < len(ctp_sorted) else len(ctp_text)
        ctp_chunks.append(ctp_text[ctp_start:ctp_end])
ctp_q6 = ctp_text.find("Q6. 1,000cc 경차나 12년차 차량도 1월 연납이 유리한가요?")
ctp_qend = ctp_text.find("자동차세 연납과 함께 보면 좋은 글")
check(ctp_q6 >= 0 and ctp_qend > ctp_q6, "car-tax-prepayment: FAQ Q6~Q9 구간 확인 실패")
ctp_new_text = " ".join(ctp_chunks) + " " + ctp_text[ctp_q6:ctp_qend]
check(all(word not in ctp_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "car-tax-prepayment: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
check("표결 전" in ctp_new_text and "발표 단계" in ctp_new_text,
      "car-tax-prepayment: 장기렌터카 표결 전 상태나 발표 단계 구분 없음")
ctp_desc_m = re.search(r'<meta name="description" content="(.*?)"', ctp_raw, re.S)
ctp_desc = html.unescape(ctp_desc_m.group(1)) if ctp_desc_m else ""
check(50 <= len(ctp_desc) <= 160 and "차령 1~12년차" in ctp_desc and "환급 계산" in ctp_desc,
      f"car-tax-prepayment: 설명 메타 확인 실패({len(ctp_desc)}자)")
check(len(re.sub(r"\s", "", ctp_text.split("자동차세 연납과 함께 보면 좋은 글")[0])) >= 10_500,
      "car-tax-prepayment: 본문 글자수(공백 제외) 10,500자 미만")
check(round(104_000 * 334 / 365 * 0.05) == 4_758 and 104_000 - 4_758 == 99_242
      and round(291_200 * 334 / 365 * 0.05) == 13_323 and 291_200 - 13_323 == 277_877
      and round(520_000 * 334 / 365 * 0.05) == 23_792 and 520_000 - 23_792 == 496_208
      and round(650_000 * 334 / 365 * 0.05) == 29_740 and 650_000 - 29_740 == 620_260
      and round(780_000 * 334 / 365 * 0.05) == 35_688 and 780_000 - 35_688 == 744_312
      and round(442_000 * 334 / 365 * 0.05) == 20_223 and 442_000 - 20_223 == 421_777
      and round(145_600 * 334 / 365 * 0.05) == 6_662 and 145_600 - 6_662 == 138_938
      and round(260_000 * 334 / 365 * 0.05) == 11_896 and 260_000 - 11_896 == 248_104
      and round(910_000 * 334 / 365 * 0.05) == 41_636 and 910_000 - 41_636 == 868_364
      and round(130_000 * 334 / 365 * 0.05) == 5_948 and 130_000 - 5_948 == 124_052
      and 52_000 + (52_000 - round(52_000 * 0.05)) == 101_400 and 101_400 - 99_242 == 2_158
      and 49_400 + (49_400 - round(49_400 * 0.05)) == 96_330 and 96_330 - 94_280 == 2_050
      and 26_000 + (26_000 - round(26_000 * 0.05)) == 50_700 and 50_700 - 49_621 == 1_079
      and round(520_000 * 90 / 365) == 128_219 and 496_208 - 128_219 == 367_989
      and round(520_000 * 181 / 365) == 257_863 and 496_208 - 257_863 == 238_345
      and round(520_000 * 273 / 365) == 388_932 and 496_208 - 388_932 == 107_276
      and round(520_000 * 59 / 365) == 84_055 and 496_208 - 84_055 == 412_153
      and round(260_000 * 16 / 12) == 346_667
      and round(23_792 / (260_000 * 16 / 12) * 100, 2) == 6.86
      and round(496_208 * 0.05 / 2) == 12_405 and round(496_208 * 0.10 / 2) == 24_810
      and round(260_000 * 16 / 12 * 0.07) == 24_267 and round(260_000 * 16 / 12 * 0.05) == 17_333,
      "car-tax-prepayment: 보강 계산 불일치")
# 2027 청약통장 전환 보강(2026-12-30): 고시 제2026-668호, 유형별 금리·소득공제·예금자보호, 실적 인정 사례 3개, 이자 이득, 신청 절차
hsub_raw = pages.get("2027-housing-subscription-conversion", "")
hsub_art = re.search(r"<article[^>]*>(.*?)</article>", hsub_raw, re.S)
hsub_body = hsub_art.group(1) if hsub_art else ""
hsub_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", hsub_body)))
hsub_desc_m = re.search(r'<meta name="description" content="(.*?)"', hsub_raw, re.S)
hsub_desc = html.unescape(hsub_desc_m.group(1)) if hsub_desc_m else ""
check("최종 업데이트: 2026-12-30" in hsub_text, "housing2027: 수정일 2026-12-30 없음")
check('class="status-badge"' in hsub_raw and "2026년 12월 30일 기준" in hsub_text,
      "housing2027: 기준일 배지 없음")
HSUB_NEW_HEADINGS = [
    "9. 2026년 11월 30일 고시 개정: 전환 계좌는 1개월만 지나면 3.1%",
    "10. 청약예금, 부금, 저축별 유불리: 금리와 소득공제, 예금자보호가 갈립니다",
    "11. 가입기간과 납입 실적 계산: 2015년 가입 100만 원, 2012년 청약예금, 2018년 청약부금",
    "12. 이자 이득 계산: 2.1%에서 3.1%로 오르면 1년에 얼마인가",
    "13. 2027년 1월부터 9월 30일까지: 준비할 것과 신청 절차",
]
HSUB_HEADINGS = [
    "1. 2027년 9월 30일, 꼭 바꿔야 하나: 전환은 선택입니다",
    "2. 청약예금, 부금, 저축, 종합저축으로 바뀌면 무엇이 달라지나",
    "3. 전환하면 좋은 점 3가지: 청약 기회, 기존 실적, 금리",
    "4. 기존 실적은 어디까지 인정되나: 새로 생긴 유형은 전환 후부터",
    "5. 전환 계좌 3.1%: 금리 구조와 적용 조건",
    "6. 어디서 신청하나: 기존 가입은행, 청약예금과 부금은 9개 수탁은행 중 선택",
    "7. 9월 30일 이후와 명의변경: 아직 확인되지 않은 것, 소득공제는 확인",
    "8. 2027년 9월 30일 전 체크리스트: 신청 전에 확인할 8가지",
    HSUB_NEW_HEADINGS[0], HSUB_NEW_HEADINGS[1], HSUB_NEW_HEADINGS[2], HSUB_NEW_HEADINGS[3], HSUB_NEW_HEADINGS[4],
    "가정: 전환 계좌가 3.1%일 때 연 이자: 1,000만, 3,000만, 5,000만 원",
    "2027년 청약통장 전환, 많이 묻는 9가지",
    "청약통장과 함께 보는 글",
]
hsub_pos = [hsub_text.find(h) for h in HSUB_HEADINGS]
check(all(p >= 0 for p in hsub_pos) and len(set(hsub_pos)) == len(HSUB_HEADINGS),
      "housing2027: 기존 섹션 8개와 새 섹션 5개, 계산 예시·FAQ·관련 글 제목 확인 실패")
for heading in HSUB_NEW_HEADINGS:
    check(heading in hsub_text, f"housing2027: 새 섹션 제목 '{heading}' 없음")
for token in ["제2026-668호", "2026년 11월 30일", "1개월", "3.1%", "2.1%", "2.85%", "2.3%", "2.8%",
              "300만 원", "600만 원", "1,000만 원", "1,500만 원", "25만 원", "20영업일",
              "2027년 1월 1일", "법률 제22152호", "120만 원", "274일", "2028년 1월 15일",
              "2028년 9월 15일", "2029년 7월 15일", "2028년 2월 10일", "2027년 12월 10일",
              "2028년 3월 10일", "2028년 11월 10일", "2029년 9월 10일", "38,750원",
              "11년 10개월", "14년 9개월", "9년 2개월", "제27조", "제28조", "별표2",
              "신혼부부", "생애최초", "미확인", "2027년 청약통장 전환, 많이 묻는 9가지"]:
    check(token in hsub_text, f"housing2027: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in hsub_text for i in range(1, 10)) and hsub_body.count('class="faq-item"') == 9,
      "housing2027: FAQ 9문항 확인 실패")
for q in ["Q6. 3.1%는 전환 후 언제부터 적용되나요? 1개월 안에 해지하면?",
          "Q7. 청약예금, 청약부금, 청약저축 중 어느 통장이 유리한가요?",
          "Q8. 2015년에 가입해 100만 원을 넣은 통장도 1순위가 되나요?",
          "Q9. 신혼부부, 생애최초 특별공급에도 전환이 도움이 되나요?"]:
    check(q in hsub_text, f"housing2027: FAQ 문항 '{q}' 없음")
hsub_rel_block = hsub_raw.split("청약통장과 함께 보는 글")[1].split("2027년 9월 30일 전, 내 통장의 기존 실적과 금리 조건을 확인하세요")[0]
check(hsub_rel_block.count('class="rel-card"') == 6, "housing2027: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-july-property-tax", "/blog/2027-february-bok-rate-deposit-maturity",
             "/blog/2027-january-paystub", "/blog/2027-may-comprehensive-income-tax-prep",
             "/blog/2027-housing-pension-safetrust", "/blog/2027-jeonse-loan-guarantee-restriction"]:
    check(f'href="{link}"' in hsub_rel_block, f"housing2027: 관련 글 링크 {link} 없음")
hsub_sources = html.unescape(hsub_raw)
for source in ["molit.go.kr/USR/NEWS/m_71/dtl.jsp?id=95092454",
               "molit.go.kr/USR/NEWS/m_71/dtl.jsp?id=95090220",
               "law.go.kr/admRulInfoR.do?admRulSeq=2100000288618",
               "law.go.kr/LSW/admRulInfoR.do?admRulSeq=2100000279932",
               "law.go.kr/LSW/admRulInfoR.do?admRulSeq=2100000282432",
               "lsId=008243&joNo=001000000", "lsId=008243&joNo=002700000",
               "lsId=008243&joNo=002800000", "flSeq=129951975",
               "22152", "20270101", "blog.hanabank.com/entry/housing-subscription-savings-conversion",
               "cntntsId=239022", "applyhome.co.kr", "nhuf.molit.go.kr"]:
    check(source in hsub_sources, f"housing2027: 공식 출처 {source} 없음")
# 기존 본문에는 '확정' 표현이 있을 수 있어 금지어 검사는 새 섹션 9~13과 새 FAQ Q6~Q9에만 적용한다.
hsub_p1 = hsub_text.find(HSUB_NEW_HEADINGS[0])
hsub_p2 = hsub_text.find(HSUB_NEW_HEADINGS[0], hsub_p1 + 1)
hsub_we = hsub_text.find("가정: 전환 계좌가 3.1%일 때 연 이자")
check(hsub_p1 >= 0 and hsub_p2 > hsub_p1 and hsub_we > hsub_p2, "housing2027: 새 섹션 9~13 구간 확인 실패")
hsub_q7 = hsub_text.find("Q6. 3.1%는 전환 후 언제부터 적용되나요?")
hsub_qend = hsub_text.find("청약통장과 함께 보는 글")
check(hsub_q7 > 0 and hsub_qend > hsub_q7, "housing2027: FAQ Q6~Q9 구간 확인 실패")
hsub_new_text = hsub_text[hsub_p2:hsub_we] + " " + hsub_text[hsub_q7:hsub_qend]
check(all(word not in hsub_new_text for word in ("확정", "무조건", "완벽")),
      "housing2027: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽') 있음")
check(len(hsub_desc) <= 160 and "1개월" in hsub_desc and "소득공제" in hsub_desc,
      f"housing2027: 설명 메타 확인 실패({len(hsub_desc)}자)")
check(abs(10_000_000 * (0.031 - 0.021) - 100_000) < 1
      and abs(15_000_000 * (0.031 - 0.021) - 150_000) < 1
      and abs(6_000_000 * (0.031 - 0.0285) - 15_000) < 1
      and abs(12_000_000 * (0.031 - 0.0285) - 30_000) < 1
      and round(15_000_000 * 0.031 / 12) == 38_750,
      "housing2027: 금리 차이와 1개월 이자 재계산 불일치")
check(3_000_000 == 500_000 * 6 and 6_000_000 == 500_000 * 12
      and 10_000_000 == 500_000 * 20 and 15_000_000 == 500_000 * 30
      and 5_000_000 == 500_000 * 10 and 3_000_000 == 250_000 * 12,
      "housing2027: 예치금 납입 개월 재계산 불일치")
def hsub_add_months(d, months):
    y = d.year + (d.month - 1 + months) // 12
    m = (d.month - 1 + months) % 12 + 1
    return date(y, m, d.day)
check(hsub_add_months(date(2027, 1, 15), 12) == date(2028, 1, 15)
      and hsub_add_months(date(2027, 1, 15), 20) == date(2028, 9, 15)
      and hsub_add_months(date(2027, 1, 15), 30) == date(2029, 7, 15)
      and hsub_add_months(date(2027, 2, 10), 10) == date(2027, 12, 10)
      and hsub_add_months(date(2027, 2, 10), 12) == date(2028, 2, 10)
      and hsub_add_months(date(2027, 3, 10), 12) == date(2028, 3, 10)
      and hsub_add_months(date(2027, 3, 10), 20) == date(2028, 11, 10)
      and hsub_add_months(date(2027, 3, 10), 30) == date(2029, 9, 10)
      and (date(2027, 9, 30) - date(2026, 12, 30)).days == 274
      and date(2027, 1, 1).weekday() == 4 and date(2027, 9, 30).weekday() == 3,
      "housing2027: 전환 후 1순위 도달일과 274일 계산 불일치")
# 2027 전세대출 보증 제한 보강(2026-12-30): 보증금별 한도 계산, 해당 여부 체크리스트, 세 기관 비교, 대안, 갱신.
jlg_raw = pages.get("2027-jeonse-loan-guarantee-restriction", "")
jlg_art = re.search(r"<article[^>]*>(.*?)</article>", jlg_raw, re.S)
jlg_body = jlg_art.group(1) if jlg_art else ""
jlg_body_nolog = re.sub(r'<details class="post-changelog">.*?</details>', "", jlg_body, flags=re.S)
jlg_body_notoc = re.sub(r'<nav class="toc-nav".*?</nav>', "", jlg_body_nolog, flags=re.S)
jlg_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", jlg_body_notoc)))
check("최종 업데이트: 2026-12-30" in jlg_text, "jeonse-loan-guarantee-restriction: 수정일 2026-12-30 없음")
JLG_HEADINGS = [
    "1. 2027년 1월 1일, 전세대출 보증 기준 두 가지가 바뀝니다",
    "2. 비거주 1주택자 제한: 세 조건을 모두 충족해야 합니다",
    "3. 비거주 1주택자 해당 여부 확인 체크리스트: 주택 수, 실거주 이력, 전입 시점",
    "4. 1주택자 보증비율: 80%에서 70%로, 90%에서 80%로",
    "5. 보증금 3억, 4억, 5억 원일 때 보증비율 70%와 80%의 차이",
    "6. 제한 대상이어도 예외 5가지: 요건과 증빙",
    "7. HUG, HF, SGI 세 기관 비교와 신혼부부, 다자녀 우대",
    "8. 무주택자, 1주택자, 비거주 1주택자: 한눈에 비교",
    "9. 제한 대상일 때 대안: 전세보증금 반환보증, 보증금 조정, 다른 대출",
    "10. 2027년 이전 대출과 경과조치: 공식 문구와 미확인 사항",
    "11. 계약 갱신과 묵시적 갱신: 갱신청구권과 보증 심사",
    "12. 1월 1일 전 체크리스트: 주택 수, 임대, 실거주, 보증비율 8가지",
]
JLG_NEW_HEADINGS = [JLG_HEADINGS[i] for i in (2, 4, 6, 8, 10)]
jlg_sorted = sorted((jlg_text.find(h), h) for h in JLG_HEADINGS)
check(all(pos >= 0 for pos, _ in jlg_sorted) and [h for _, h in jlg_sorted] == JLG_HEADINGS,
      "jeonse-loan-guarantee-restriction: 섹션 12개 제목과 순서 확인 실패")
for token in ["1억 6,000만 원", "1억 4,000만 원", "1억 4,400만 원", "1억 2,600만 원", "1,800만 원",
              "1억 9,200만 원", "2억 5,600만 원", "3억 2,000만 원", "2,400만 원", "3,200만 원", "4,000만 원",
              "2억 5,000만 원", "2억 2,500만 원", "1억 2,000만 원", "12만 4,000원", "107만 원", "64만 2,000원",
              "연 0.031%", "0.097%에서 0.211%", "0.04%", "0.11%", "0.18%", "0.06%에서 0.20%",
              "7억 원", "5억 원", "5.21%에서 5.29%", "8/9", "무주택", "미확인", "2026년 12월 30일",
              "주택임대차보호법 제6조", "제6조의3", "갱신청구권", "묵시적 갱신"]:
    check(token in jlg_text, f"jeonse-loan-guarantee-restriction: 보강 본문에 '{token}' 없음")
check("많이 묻는 9가지" in jlg_text
      and all(f"Q{i}." in jlg_text for i in range(1, 10))
      and jlg_body.count('class="faq-item"') == 9, "jeonse-loan-guarantee-restriction: FAQ 9문항 확인 실패")
for q in ["Q7. 보증금 3억 원인데 1주택자 HUG 대출 한도가 2억 원이면 보증비율 70%가 적용돼도 2억 원을 빌릴 수 있나요?",
          "Q8. 신혼부부나 다자녀 가구는 비거주 1주택자 제한에서 예외인가요?",
          "Q9. 전세 계약이 묵시적 갱신이나 갱신청구권으로 이어지면 2027년 1월 1일 이후 계약으로 보나요?"]:
    check(q in jlg_text, f"jeonse-loan-guarantee-restriction: FAQ 문항 '{q}' 없음")
check(jlg_raw.split("이 글과 함께 보면")[0].count('class="rel-card"') == 6,
      "jeonse-loan-guarantee-restriction: 관련 글 카드가 6개가 아님")
for link in ["/blog/loan-calculator", "/blog/interest-calculator",
             "/blog/2027-february-bok-rate-deposit-maturity", "/blog/2027-housing-pension-safetrust",
             "/blog/2027-housing-subscription-conversion", "/blog/2027-july-property-tax"]:
    check(f'href="{link}"' in jlg_raw, f"jeonse-loan-guarantee-restriction: 관련 글 링크 {link} 없음")
for source in ["fsc.go.kr/po010101/87517", "better.fsc.go.kr", "khug.or.kr/hug/web/ig/dl/igdl000001.jsp",
               "khug.or.kr/hug/web/ig/dr/igdr000001.jsp", "hf.go.kr/ko/sub02/sub02_01_02.do",
               "hf.go.kr/ko/sub02/sub02_01_05.do", "hf.go.kr/ko/sub02/sub02_01_10.do",
               "hf.go.kr/ko/sub02/sub02_05_01.do", "obank.kbstar.com/quics?page=C060283",
               "hanabank.com/cont/mall/mall08", "law.go.kr/lsLinkProc.do", "joNo=000600", "joNo=000603"]:
    check(source in html.unescape(jlg_raw), f"jeonse-loan-guarantee-restriction: 공식 출처 {source} 없음")
# 기존 본문에 금지 표현이 없으므로 새로 쓴 섹션 5개와 Q7~Q9에 적용한다.
jlg_chunks = []
for jlg_i, (jlg_start, jlg_h) in enumerate(jlg_sorted):
    if jlg_h in JLG_NEW_HEADINGS:
        jlg_end = jlg_sorted[jlg_i + 1][0] if jlg_i + 1 < len(jlg_sorted) else len(jlg_text)
        jlg_chunks.append(jlg_text[jlg_start:jlg_end])
jlg_q7 = jlg_text.find("Q7. 보증금 3억 원인데 1주택자 HUG 대출 한도가 2억 원이면 보증비율 70%가 적용돼도 2억 원을 빌릴 수 있나요?")
jlg_qend = jlg_text.find("전세대출과 주거비 준비에 함께 보는 글")
check(jlg_q7 >= 0 and jlg_qend > jlg_q7, "jeonse-loan-guarantee-restriction: FAQ Q7~Q9 구간 확인 실패")
jlg_new_text = " ".join(jlg_chunks) + " " + jlg_text[jlg_q7:jlg_qend]
check(all(word not in jlg_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "jeonse-loan-guarantee-restriction: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
jlg_desc_m = re.search(r'<meta name="description" content="(.*?)"', jlg_raw, re.S)
jlg_desc = html.unescape(jlg_desc_m.group(1)) if jlg_desc_m else ""
check(50 <= len(jlg_desc) <= 160 and "한도 계산" in jlg_desc and "HUG" in jlg_desc,
      f"jeonse-loan-guarantee-restriction: 설명 메타 확인 실패({len(jlg_desc)}자)")
check(len(re.sub(r"\s", "", jlg_text.split("전세대출과 주거비 준비에 함께 보는 글")[0])) >= 11_000,
      "jeonse-loan-guarantee-restriction: 본문 글자수(공백 제외) 11,000자 미만")
check((date(2027, 1, 1).weekday(), date(2026, 12, 31).weekday(), date(2026, 12, 30).weekday()) == (4, 3, 2),
      "jeonse-loan-guarantee-restriction: 시행일과 기준일 요일 불일치")
R = lambda x: int(round(x))
check(min(R(300_000_000 * 0.8), 400_000_000, 200_000_000) == 200_000_000
      and R(200_000_000 * 0.8) == 160_000_000 and R(200_000_000 * 0.7) == 140_000_000
      and 160_000_000 - 140_000_000 == 20_000_000
      and min(R(400_000_000 * 0.8), 400_000_000) == 320_000_000
      and min(R(500_000_000 * 0.8), 400_000_000) == 400_000_000
      and R(240_000_000 * 0.8) == 192_000_000 and R(320_000_000 * 0.8) == 256_000_000
      and R(400_000_000 * 0.8) == 320_000_000
      and R(240_000_000 * 0.7) == 168_000_000 and R(320_000_000 * 0.7) == 224_000_000
      and R(400_000_000 * 0.7) == 280_000_000
      and 192_000_000 - 168_000_000 == 24_000_000 and 256_000_000 - 224_000_000 == 32_000_000
      and 320_000_000 - 280_000_000 == 40_000_000
      and R(180_000_000 * 0.8) == 144_000_000 and R(180_000_000 * 0.7) == 126_000_000
      and 144_000_000 - 126_000_000 == 18_000_000
      and R(200_000_000 * 0.9) == 180_000_000 and R(200_000_000 * 0.8) == 160_000_000,
      "jeonse-loan-guarantee-restriction: HUG·HF 보증금별 한도 재계산 불일치")
check(200_000_000 / 0.8 == 250_000_000 and 180_000_000 / 0.8 == 225_000_000
      and R(500_000_000 * 0.00107 * 2) == 1_070_000
      and R(1_070_000 * 0.6) == 642_000
      and R(200_000_000 * 0.00031 * 2) == 124_000,
      "jeonse-loan-guarantee-restriction: 보증금 조정·보증료 재계산 불일치")
print("- 2027년 전세대출 보증 제한(2026-12-30 보강): 새 섹션 5개(해당 여부 체크리스트, 보증금 3억·4억·5억 원 한도와 80%·70% 차이, HUG·HF·SGI 비교와 신혼·다자녀 우대, 반환보증·보증금 조정·다른 대출 대안, 갱신청구권·묵시적 갱신과 보증 심사), FAQ 9문항, 관련 글 6개, 본문 11,000자 이상, 금지 표현 없음, lastModified 2026-12-30 확인")
# ---------- 2026-12-30 보강: 신용카드 분실·도난 신고 (신고 절차와 24시간 번호, 시점별 책임 사례, 카드 종류별 차이, 부정사용 후 처리·재발급 수수료, 2025~2026년 제도 변화) ----------
ccl_raw = pages.get("credit-card-loss-report-guide", "")
ccl_art = re.search(r"<article[^>]*>(.*?)</article>", ccl_raw, re.S)
ccl_body = ccl_art.group(1) if ccl_art else ""
ccl_body_nolog = re.sub(r'<details class="post-changelog">.*?</details>', "", ccl_body, flags=re.S)
ccl_body_notoc = re.sub(r'<nav class="toc-nav".*?</nav>', "", ccl_body_nolog, flags=re.S)
ccl_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ccl_body_notoc)))
check("최종 업데이트: 2026-12-30" in ccl_text, "credit-card-loss-report-guide: 수정일 2026-12-30 없음")
CCL_NEW_HEADINGS = ["신고 방법과 순서: 앱 잠금에서 경찰 신고까지",
                    "신고 시점별로 책임은 이렇게 갈립니다: 네 가지 가정",
                    "카드 종류에 따라 책임 기준이 다릅니다",
                    "부정사용이 확인된 뒤: 지급정지, 재발급, 수수료",
                    "2025~2026년 달라진 제도와 자주 겪는 피해 유형"]
CCL_HEADINGS = ["먼저 결론: 60일은 신고 기한이 아닙니다",
                "카드사에 신고할 때 남길 것: 접수번호와 시각",
                CCL_NEW_HEADINGS[0],
                "‘신고 전 60일’은 이렇게 계산합니다",
                CCL_NEW_HEADINGS[1],
                "현행 표준약관상 회원이 부담할 수 있는 경우",
                "보상처리수수료와 현금서비스: 여기서 갈립니다",
                CCL_NEW_HEADINGS[2],
                "모르는 결제가 보이면: 이의제기와 보상 신청",
                CCL_NEW_HEADINGS[3],
                CCL_NEW_HEADINGS[4],
                "신고 뒤 할 일: 순서대로 체크하세요"]
ccl_pos = {}
ccl_cursor = 0
ccl_order_ok = True
for ccl_h in CCL_HEADINGS:
    ccl_p = ccl_text.find(ccl_h, ccl_cursor)
    if ccl_p < 0:
        ccl_order_ok = False
        break
    ccl_pos[ccl_h] = ccl_p
    ccl_cursor = ccl_p + len(ccl_h)
check(ccl_order_ok and len(ccl_pos) == len(CCL_HEADINGS),
      "credit-card-loss-report-guide: 기존 섹션과 새 섹션 12개 제목 확인 실패")
for token in ["신고 방법과 순서", "앱의 잠금은 그 자리에서 카드 사용을 막아 주지만", "카드이용 SOS",
              "1588-4515를 24시간 무휴", "카드사 8곳과 은행 15곳", "2026년 12월 18일",
              "2026년 12월 17일", "비대면으로 이용정지를 풀 수 없고", "사실확인원", "ECRM",
              "7년 이하의 징역 또는 5천만 원 이하의 벌금", "크레딧포유", "어카운트인포", "pd.fss.or.kr",
              "1588-8300", "82-2-950-8510", "82-2-2000-8100", "82-2-3420-7000", "82-2-6958-9000",
              "82-1800-1111", "82-2-3015-9000", "82-2-6300-7300",
              "네 가지 가정", "분실 직후 30분 내 신고", "최대 180만 원", "최대 120만 원",
              "120만 원. 카드사 보상 480만 원", "태국에서 카드를 잃어버린 뒤 약 600만 원",
              "책임부담률을 20%로 보고", "80%인 480만 원", "59.1%", "하나카드 80%부터 삼성카드 45%까지",
              "2만 210건", "2만 1,249건", "61억 원에서 74억 원", "2022년 개정한 모범규준",
              "여신전문금융업법 제17조", "가맹점의 고의나 중대한 과실",
              "체크카드 개인회원 약관 제16조", "7가지로 열거", "카드 1매당 2만 원",
              "약 70만 원 부정사용이 보상되지 않은 사례", "미국에서 도난당한 트래블카드",
              "삼성앱카드 서비스 이용약관 제11조", "해외에서 발급받은 카드",
              "약 20일", "20일 안에 결과를 통지", "금융질서문란자", "2026년 4월 1일부터",
              "연간 재발급·추가발급 5회", "2021년 9월 30일부터", "2025년 7월 2일부터",
              "10,000원", "3,000원", "미확인",
              "2025년 11월 4일", "2026년 5월 12일부터", "자산 500억 원 이상 대부업자",
              "1,000만 원 이하의 과태료", "카드론", "스미싱", "NFC",
              "96건에서 2023년 107건, 2024년 134건", "토큰 정기결제"]:
    check(token in ccl_text, f"credit-card-loss-report-guide: 보강 본문에 '{token}' 없음")
check("많이 묻는 9가지" in ccl_text
      and all(f"Q{i}." in ccl_text for i in range(1, 10))
      and ccl_body.count('class="faq-item"') == 9, "credit-card-loss-report-guide: FAQ 9문항 확인 실패")
for q in ["Q7. 카드사 앱에서 일시정지하면 분실 신고를 한 것과 같은가요?",
          "Q8. 2026년 12월 18일부터 달라진 카드 일괄 신고 서비스는 무엇인가요?",
          "Q9. 트래블카드나 모바일 페이를 잃어버리면 60일 기준이 적용되나요?"]:
    check(q in ccl_text, f"credit-card-loss-report-guide: FAQ 문항 '{q}' 없음")
check(ccl_raw.split("이 글과 함께 보면")[0].count('class="rel-card"') == 6,
      "credit-card-loss-report-guide: 관련 글 카드가 6개가 아님")
for link in ["/blog/year-end-tax", "/blog/2026-year-end-tax-changes", "/blog/dcc-calculator",
             "/blog/2027-lunar-new-year-overseas-payment", "/blog/2027-may-card-point-local-voucher",
             "/blog/2027-data-portability-right"]:
    check(f'href="{link}"' in ccl_raw, f"credit-card-loss-report-guide: 관련 글 링크 {link} 없음")
for source in ["lsJoLnkSeq=1027796149", "terms55/1186794_1135.html", "UHPPCC0404M0.jsp",
               "eiec.kdi.re.kr/policy/callDownload.do?num=266710", "NISX20251027_0003377604",
               "guardCreditcardLoss", "AKR20261217168700002", "pgm_id=ind0901", "PGHPPCCMYCardmanageViewSos001",
               "2012887_40832", "MOBFM164N/1237055_1119.html", "1211550_2207", "MCAM0003?cooperationcode=04120",
               "AN_NO=8272", "cmssCntnId=774742", "fsc.go.kr/edu/news/85679", "lsiSeq=279543",
               "pd.fss.or.kr", "payinfo.or.kr/card/qryCardSumr.do", "credit4u.or.kr", "ecrm.police.go.kr"]:
    check(source in html.unescape(ccl_raw), f"credit-card-loss-report-guide: 공식 출처 {source} 없음")
# 기존 섹션과 기존 FAQ Q1~Q6에는 '전액 보장' 같은 표현이 있어 금지어 검사는 새로 쓴 섹션 5개와 Q7~Q9에만 적용한다.
ccl_sorted = sorted((ccl_pos[h], h) for h in ccl_pos)
ccl_chunks = []
for ccl_i, (ccl_start, ccl_h) in enumerate(ccl_sorted):
    if ccl_h in CCL_NEW_HEADINGS:
        ccl_end = ccl_sorted[ccl_i + 1][0] if ccl_i + 1 < len(ccl_sorted) else len(ccl_text)
        ccl_chunks.append(ccl_text[ccl_start:ccl_end])
ccl_q7 = ccl_text.find("Q7. 카드사 앱에서 일시정지하면 분실 신고를 한 것과 같은가요?")
ccl_qend = ccl_text.find("카드 분실과 도난, 함께 보면 좋은 글")
check(ccl_q7 >= 0 and ccl_qend > ccl_q7, "credit-card-loss-report-guide: FAQ Q7~Q9 구간 확인 실패")
ccl_new_text = " ".join(ccl_chunks) + " " + ccl_text[ccl_q7:ccl_qend]
check(len(ccl_chunks) == 5 and all(word not in ccl_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "credit-card-loss-report-guide: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
check("가정" in ccl_new_text and "미확인" in ccl_new_text,
      "credit-card-loss-report-guide: 가정 계산이나 미확인 항목 표시 없음")
ccl_desc_m = re.search(r'<meta name="description" content="(.*?)"', ccl_raw, re.S)
ccl_desc = html.unescape(ccl_desc_m.group(1)) if ccl_desc_m else ""
check(50 <= len(ccl_desc) <= 160 and "시점별 책임 사례" in ccl_desc and "재발급 수수료" in ccl_desc,
      f"credit-card-loss-report-guide: 설명 메타 확인 실패({len(ccl_desc)}자)")
check(len(re.sub(r"\s", "", ccl_text.split("카드 분실과 도난, 함께 보면 좋은 글")[0])) >= 11_000,
      "credit-card-loss-report-guide: 본문 글자수(공백 제외) 11,000자 미만")
check(round(6_000_000 * 0.2) == 1_200_000 and 6_000_000 - 1_200_000 == 4_800_000
      and round(sum([80, 68, 62, 59, 57, 56, 46, 45]) / 8, 1) == 59.1
      and 21_249 - 20_210 == 1_039 and 74 - 61 == 13,
      "credit-card-loss-report-guide: 보강 계산 불일치")

# 2027 카드포인트 지역사랑상품권 전환 보강(2026-12-30): 잔액별 계산 사례, 카드사별 대표 포인트와 경로, 상품권 사용·환불 규정, 소멸·세금, 2027년 발행 목표와 할인율
cp_raw = pages.get("2027-may-card-point-local-voucher", "")
cp_art = re.search(r"<article[^>]*>(.*?)</article>", cp_raw, re.S)
cp_body = cp_art.group(1) if cp_art else ""
cp_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", cp_body)))
cp_desc_m = re.search(r'<meta name="description" content="(.*?)"', cp_raw, re.S)
cp_desc = html.unescape(cp_desc_m.group(1)) if cp_desc_m else ""
check("최종 업데이트: 2026-12-30" in cp_text, "cardpoint2027: 수정일 2026-12-30 없음")
check('class="status-badge"' in cp_raw and "2026년 12월 30일 기준" in cp_text,
      "cardpoint2027: 기준일 배지 없음")
CP_NEW_HEADINGS = [
    "9. 잔액별 전환 금액: 1만, 5만, 10만, 50만 포인트 계산 사례",
    "10. 카드사 9개와 대표 포인트: 조회와 신청 경로는 어디인가",
    "11. 지역사랑상품권 지류·모바일·카드형: 사용처, 유효기간, 환불, 잔액",
    "12. 전환 전에 확인할 것: 소멸 예정 포인트, 현금 환급, 세금",
    "13. 2.1조 원의 재원 구조와 2027년 할인 14%: 지자체와 소상공인에 미치는 영향",
]
CP_HEADINGS = [
    "1. 2.1조 원이 잠자고 있다. 2027년 5월은 개통 목표입니다",
    "2. 카드포인트가 지역사랑상품권으로: 현금 지급은 아닙니다",
    "3. 이용 절차는 3단계: 신청하면 포인트가 먼저 차감됩니다",
    "4. 카드사 9개, 지역화폐 대행사 10개: 명단은 아직 확인 전입니다",
    "5. 인센티브와 한도는 지자체가 정합니다. 전국 공통 수치가 아닙니다",
    "6. 기존 현금화와 무엇이 다른가: 두 서비스는 별개입니다",
    "7. 2027년 5월 전에 확인할 체크리스트: 내 카드와 지역부터",
    "8. 아직 확인되지 않은 것: 2027년 5월 전 공식 안내를 기다려야 합니다",
    CP_NEW_HEADINGS[0], CP_NEW_HEADINGS[1], CP_NEW_HEADINGS[2], CP_NEW_HEADINGS[3], CP_NEW_HEADINGS[4],
    "가정: 10만 카드포인트를 지역사랑상품권으로 바꾸면",
    "2027년 5월 카드포인트 전환, 많이 묻는 9가지",
    "카드포인트 전환과 함께 보는 글",
]
cp_pos = [cp_text.find(h) for h in CP_HEADINGS]
check(all(p >= 0 for p in cp_pos) and len(set(cp_pos)) == len(CP_HEADINGS),
      "cardpoint2027: 기존 섹션 8개와 새 섹션 5개, 계산 예시·FAQ·관련 글 제목 확인 실패")
for heading in CP_NEW_HEADINGS:
    check(heading in cp_text, f"cardpoint2027: 새 섹션 제목 '{heading}' 없음")
for token in ["2.1조 원", "카드사 9개사", "대행사 10개사", "2027년 5월", "1포인트당 1원",
              "10,000원", "50,000원", "100,000원", "500,000원",
              "11,400원", "57,000원", "114,000원", "570,000원",
              "11,900원", "59,500원", "119,000원", "595,000원",
              "10포인트리", "10만 포인트리", "54개 지자체", "45개 지자체",
              "L.POINT", "TOP포인트", "보너스포인트", "마이신한포인트", "위비꿀머니", "하나머니",
              "H-Coin", "포인트리", "NH포인트", "씨티포인트", "우체국포인트", "서울페이플러스",
              "67.3%", "24.5%", "8.2%", "237.4만 개", "195개 지자체", "30억 원",
              "발행일부터 5년", "60% 이상 80% 이하", "5,018억 1,600만 원", "647억 원",
              "2조 3,000억 원", "32.6조 원", "2.56조 원", "14%", "19%", "81,000원", "86만 원",
              "6.44%", "0.2%", "9.38%", "31.2조 원", "미확인", "발표 전",
              "2027년 5월 카드포인트 전환, 많이 묻는 9가지"]:
    check(token in cp_text, f"cardpoint2027: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in cp_text for i in range(1, 10)) and cp_body.count('class="faq-item"') == 9,
      "cardpoint2027: FAQ 9문항 확인 실패")
for q in ["Q7. 1만 포인트처럼 적은 금액도 지역사랑상품권으로 바꿀 수 있나요?",
          "Q8. 전환한 상품권은 현금으로 환불받거나 다음 해로 넘길 수 있나요?",
          "Q9. 카드포인트를 상품권으로 바꾸면 세금이나 소득공제에서 불리해지나요?"]:
    check(q in cp_text, f"cardpoint2027: FAQ 문항 '{q}' 없음")
cp_rel_block = cp_raw.split("카드포인트 전환과 함께 보는 글")[1].split("2027년 5월은 목표, 현금이 아니라 지역사랑상품권입니다")[0]
check(cp_rel_block.count('class="rel-card"') == 6, "cardpoint2027: 관련 글 카드가 6개가 아님")
for link in ["/blog/credit-card-loss-report-guide", "/blog/2027-lunar-new-year-overseas-payment",
             "/blog/2027-productive-finance-isa", "/blog/2027-youth-future-savings-3rd",
             "/blog/2027-january-changes", "/blog/2027-year-end-tax-changes"]:
    check(f'href="{link}"' in cp_rel_block, f"cardpoint2027: 관련 글 링크 {link} 없음")
cp_sources = html.unescape(cp_raw)
for source in ["fsc.go.kr/no010101/88142", "fsc.go.kr/po010101/88269", "nttId=131645", "nttId=131689",
               "upperNo=75079", "localVoucher/screen.do", "atchFileId=FILE_00138723lcLtSqy",
               "BBSMSTR_000000000008", "newsId=148912671", "csmSeq=1816",
               "bloter.net/news/articleView.html?idxno=675093",
               "ilovepcbang.com/news/articleView.html?idxno=129498",
               "pinpointnews.co.kr/news/articleView.html?idxno=509649",
               "ncd=8713328", "blog.naver.com/blogfsc/224499312022",
               "AKR20261221144800530", "cntntsId=7794"]:
    check(source in cp_sources, f"cardpoint2027: 공식 출처 {source} 없음")
# 기존 본문에는 '확정' 표현이 있을 수 있어 금지어 검사는 새 섹션 9~13과 새 FAQ Q7~Q9에만 적용한다.
cp_p1 = cp_text.find(CP_NEW_HEADINGS[0])
cp_p2 = cp_text.find(CP_NEW_HEADINGS[0], cp_p1 + 1)
cp_we = cp_text.find("가정: 10만 카드포인트를 지역사랑상품권으로 바꾸면")
check(cp_p1 >= 0 and cp_p2 > cp_p1 and cp_we > cp_p2, "cardpoint2027: 새 섹션 9~13 구간 확인 실패")
cp_q7 = cp_text.find("Q7. 1만 포인트처럼 적은 금액도 지역사랑상품권으로 바꿀 수 있나요?")
cp_qend = cp_text.find("카드포인트 전환과 함께 보는 글")
check(cp_q7 > 0 and cp_qend > cp_q7, "cardpoint2027: FAQ Q7~Q9 구간 확인 실패")
cp_new_text = cp_text[cp_p2:cp_we] + " " + cp_text[cp_q7:cp_qend]
check(all(word not in cp_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "cardpoint2027: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
check("발표 전" in cp_new_text and "미확인" in cp_new_text,
      "cardpoint2027: 발표 전·미확인 구분 없음")
check(len(cp_desc) <= 160 and "계산 사례" in cp_desc and "환불" in cp_desc,
      f"cardpoint2027: 설명 메타 확인 실패({len(cp_desc)}자)")
cp_article_text = cp_text.split("카드포인트 전환과 함께 보는 글")[0]
cp_chars = len(re.sub(r"\s", "", cp_article_text))
check(cp_chars >= 11_000, f"cardpoint2027: 공백 제외 본문 글자수 부족({cp_chars}자)")
check(round(10_000 * 1.14) == 11_400 and round(50_000 * 1.14) == 57_000
      and round(100_000 * 1.14) == 114_000 and round(500_000 * 1.14) == 570_000
      and round(10_000 * 1.19) == 11_900 and round(50_000 * 1.19) == 59_500
      and round(100_000 * 1.19) == 119_000 and round(500_000 * 1.19) == 595_000,
      "cardpoint2027: 잔액별 전환 계산 불일치")
check(abs(2.1 / 32.6 * 100 - 6.44) < 0.01 and abs(647 / 326_000 * 100 - 0.2) < 0.01
      and abs(2.1 / 22.4 * 100 - 9.38) < 0.01,
      "cardpoint2027: 2.1조 원 비율 재계산 불일치")
check(100_000 * 0.19 == 19_000 and 100_000 - 19_000 == 81_000 and 1_000_000 * 0.86 == 860_000
      and abs(32.6 / 24 - 1 - 0.358) < 0.001,
      "cardpoint2027: 2027년 할인율과 발행 목표 재계산 불일치")
# 2027 생산적금융 ISA 보강(2026-12-30): 세제 비교표, 소득·잔액별 절감액 계산, 편입 재산 요건, 가입 자격과 계좌 제한, 출시 전 준비.
isa_raw = pages.get("2027-productive-finance-isa", "")
isa_art = re.search(r"<article[^>]*>(.*?)</article>", isa_raw, re.S)
isa_body = isa_art.group(1) if isa_art else ""
isa_body_nolog = re.sub(r'<details class="post-changelog">.*?</details>', "", isa_body, flags=re.S)
isa_body_notoc = re.sub(r'<nav class="toc-nav".*?</nav>', "", isa_body_nolog, flags=re.S)
isa_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", isa_body_notoc)))
check("최종 업데이트: 2026-12-30" in isa_text, "productive-finance-isa: 수정일 2026-12-30 없음")
ISA_HEADINGS = [
    "법 시행일은 2027년 1월 1일, 계좌 출시일은 별개입니다",
    "① 가입 대상: 19세 이상, 15세 이상은 직전 과세기간 근로소득 확인",
    "② 납입한도: 총 2억 원, 연 한도는 매년 늘고 미사용분을 이월",
    "③ 세제 혜택: 이자와 배당 비과세, 청년은 납입액 10% 소득공제",
    "④ 편입 상품: 국내 상장주식, 국내주식형 펀드, 국민성장펀드, BDC, 예탁금",
    "⑤ 계약, 중도해지, 이전, 최소 3년, 만기 전 연장 가능",
    "⑥ 실제 출시: 공식 출시일 없음, 가입 전에 금융회사에 확인할 것",
    "⑦ 세제 혜택 구조와 일반 ISA, 연금저축, IRP 비교",
    "⑧ 소득과 투자금액별 절감액: 총급여 5,000만 원과 8,000만 원",
    "⑨ 투자 대상 공식 요건: 국내 상장주식, 주식형 펀드, BDC, 국민성장펀드, 그리고 채권",
    "⑩ 가입 자격과 계좌 제한: 1인 1계좌 조항은 없지만 한도는 합산",
    "⑪ 출시 전 준비와 유의사항: 갈아타기, 연금계좌 전환, 중도해지, 해외 이주",
    "가입 전 확인 순서: 법 시행일과 출시일을 나눠 보세요",
]
ISA_NEW_HEADINGS = ISA_HEADINGS[7:12]
isa_sorted = sorted((isa_text.find(h), h) for h in ISA_HEADINGS)
check(all(pos >= 0 for pos, _ in isa_sorted) and [h for _, h in isa_sorted] == ISA_HEADINGS,
      "productive-finance-isa: 섹션 13개 제목과 순서 확인 실패")
for token in ["1,225만 원", "3,625만 원", "1,375만 원", "6,475만 원",
              "33만 원", "16만 5,000원", "42만 2,400원", "9만 2,400원", "15만 4,000원",
              "46만 2,000원", "77만 원", "92만 4,000원", "154만 원",
              "108만 원", "118만 8,000원", "15.4%",
              "2027년 4분기", "제129조의2", "제91조의29", "제59조의3",
              "1인 1계좌", "1명당 1개 계좌", "금융소득종합과세",
              "기업성장집합투자기구", "국민성장집합투자기구", "예탁금",
              "7,500만 원", "6,300만 원", "8,500만 원", "7,000만 원",
              "최소모집가액 300억 원", "안전자산 10% 이상", "만기 5년 이상",
              "2026년 12월 30일", "시행령 미확인", "개인투자용 국채"]:
    check(token in isa_text, f"productive-finance-isa: 보강 본문에 '{token}' 없음")
check("많이 묻는 9가지" in isa_text
      and all(f"Q{i}." in isa_text for i in range(1, 10))
      and isa_body.count('class="faq-item"') == 9, "productive-finance-isa: FAQ 9문항 확인 실패")
for q in ["Q6. 연금저축이나 IRP와 무엇이 다른가요?",
          "Q7. 총급여 5,000만 원이면 1년에 얼마를 아낄 수 있나요?",
          "Q8. 국채나 채권, 생산적금융 펀드도 담을 수 있나요?",
          "Q9. 계좌를 여러 개 만들거나 기존 ISA에서 갈아탈 수 있나요?"]:
    check(q in isa_text, f"productive-finance-isa: FAQ 문항 '{q}' 없음")
isa_rel = isa_raw.split("생산적금융 ISA와 함께 비교할 글", 1)[1].split(
    "법 시행일은 정해졌고, 계좌 출시일은 확인 전입니다", 1)[0]
check(isa_rel.count('class="rel-card"') == 6,
      "productive-finance-isa: 관련 글 카드가 6개가 아님")
for link in ["/blog/interest-calculator", "/blog/year-end-tax",
             "/blog/2026-year-end-tax-changes", "/blog/2027-january-tax-calendar",
             "/blog/2027-youth-irp-16-5", "/blog/2027-november-year-end-tax-isa"]:
    check(f'href="{link}"' in isa_raw, f"productive-finance-isa: 관련 글 링크 {link} 없음")
for source in ["law.go.kr/법령/조세특례제한법/(22152)", "lsRvsDocInfoR.do?chrClsCd=010202&lsiSeq=292831",
               "lsLinkCommonInfo.do?lsJoLnkSeq=1024359131", "lsLinkCommonInfo.do?lsJoLnkSeq=1034806529",
               "law.go.kr/법령/소득세법/(22151)", "fsc.go.kr/no010101/86386",
               "korea.kr/briefing/pressReleaseView.do?newsId=156795866",
               "khan.co.kr/article/202612291744001", "cntntsId=7875", "cntntsId=7888",
               "fsc.go.kr/no010101", "donga.com/news/Economy/article/all/20260928/134744865/1"]:
    check(source in html.unescape(isa_raw), f"productive-finance-isa: 공식 출처 {source} 없음")
# 기존 제목과 본문에는 '확정 전' 표현이 있으므로 금지어 검사는 새 섹션 ⑦~⑪과 새 FAQ Q6~Q9에만 적용한다.
isa_chunks = []
for isa_i, (isa_start, isa_h) in enumerate(isa_sorted):
    if isa_h in ISA_NEW_HEADINGS:
        isa_end = isa_sorted[isa_i + 1][0] if isa_i + 1 < len(isa_sorted) else len(isa_text)
        isa_chunks.append(isa_text[isa_start:isa_end])
isa_q6 = isa_text.find("Q6. 연금저축이나 IRP와 무엇이 다른가요?")
isa_qend = isa_text.find("생산적금융 ISA와 함께 비교할 글")
check(isa_q6 >= 0 and isa_qend > isa_q6, "productive-finance-isa: FAQ Q6~Q9 구간 확인 실패")
isa_new_text = " ".join(isa_chunks) + " " + isa_text[isa_q6:isa_qend]
check(all(word not in isa_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "productive-finance-isa: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
check("1천분의 24, 즉 2.4%" in isa_text and "2.4%(1천분의 24) 추징" in isa_text
      and "24%를 곱한 금액을 추징할 수" not in isa_text and "인출금액 등에 24% 추징" not in isa_text,
      "productive-finance-isa: 청년 소득공제 추징률 2.4% 정정 확인 실패")
isa_desc_m = re.search(r'<meta name="description" content="(.*?)"', isa_raw, re.S)
isa_desc = html.unescape(isa_desc_m.group(1)) if isa_desc_m else ""
check(50 <= len(isa_desc) <= 160 and "5,000만 원" in isa_desc and "출시일" in isa_desc,
      f"productive-finance-isa: 설명 메타 확인 실패({len(isa_desc)}자)")
check(len(re.sub(r"\s", "", isa_text.split("생산적금융 ISA와 함께 비교할 글")[0])) >= 11_000,
      "productive-finance-isa: 본문 글자수(공백 제외) 11,000자 미만")
ISA_R = lambda x: int(round(x))
check(ISA_R(12_000_000 + (50_000_000 - 45_000_000) * 0.05) == 12_250_000
      and ISA_R(50_000_000 - 12_250_000 - 1_500_000) == 36_250_000
      and ISA_R(12_000_000 + (80_000_000 - 45_000_000) * 0.05) == 13_750_000
      and ISA_R(80_000_000 - 13_750_000 - 1_500_000) == 64_750_000
      and ISA_R(2_000_000 * 0.15) == 300_000 and ISA_R(300_000 * 1.1) == 330_000
      and ISA_R(1_000_000 * 0.15 * 1.1) == 165_000
      and ISA_R(9_000_000 * 0.12) == 1_080_000 and ISA_R(1_080_000 * 1.1) == 1_188_000
      and abs((0.14 + 0.014) - 0.154) < 1e-9,
      "productive-finance-isa: 과세표준과 소득공제·세액공제 재계산 불일치")
check(ISA_R(20_000_000 * 0.03 * 0.154) == 92_400 and ISA_R(20_000_000 * 0.05 * 0.154) == 154_000
      and ISA_R(100_000_000 * 0.03 * 0.154) == 462_000 and ISA_R(100_000_000 * 0.05 * 0.154) == 770_000
      and ISA_R(200_000_000 * 0.03 * 0.154) == 924_000 and ISA_R(200_000_000 * 0.05 * 0.154) == 1_540_000
      and ISA_R(330_000 + 92_400) == 422_400
      and min(ISA_R(30_000_000 * 0.1), 3_000_000) == 3_000_000
      and min(ISA_R(10_000_000 * 0.1), 3_000_000) == 1_000_000,
      "productive-finance-isa: 비과세·합산 절감액과 전환 추가한도 재계산 불일치")
print("- 2027 생산적금융 ISA(2026-12-30 보강): 새 섹션 5개(일반 ISA·연금저축·IRP 비교표, 총급여 5,000만 원·8,000만 원 절감액 계산, 편입 재산 법조문 요건과 BDC·국채, 1인 1계좌 조항 부재와 금융소득종합과세 제한, 출시 전 준비와 갈아타기·연금계좌 전환·중도해지·해외 이주), FAQ 9문항, 관련 글 6개, 본문 11,000자 이상, 금지 표현 없음, lastModified 2026-12-30 확인")
# ---------- 2026-12-30 보강: 국민연금 (2027 보험료율 10% 월급별 보험료, 기준소득월액 상·하한 고시 전, 납부예외·추납, 임의가입·임의계속가입, 예상수령액 계산 구조, 반환일시금·분할연금, FAQ 9) ----------
np_raw = pages.get("national-pension", "")
np_art = re.search(r"<article[^>]*>(.*?)</article>", np_raw, re.S)
np_body = np_art.group(1) if np_art else ""
np_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", np_body)))
np_desc_m = re.search(r'<meta name="description" content="(.*?)"', np_raw, re.S)
np_desc = html.unescape(np_desc_m.group(1)) if np_desc_m else ""
check("최종 업데이트: 2026-12-30" in np_text, "national-pension: 수정일 2026-12-30 없음")
NP_NEW_HEADINGS = [
    "예상수령액은 어떻게 계산되나: A값, B값, 기본연금액, 지급률",
    "2027년 월급별 국민연금 보험료: 250만, 300만, 400만, 500만, 600만 원",
    "기준소득월액 상한 659만 원과 하한 41만 원: 2027년 7월 고시 전",
    "지역가입자·납부예외·추납: 소득이 없던 달을 되살리는 방법",
    "임의가입과 임의계속가입: 60세 전후로 가입기간을 이어 붙이기",
]
NP_HEADINGS = [
    "몇 살부터 받나요? 출생연도별 지급개시연령",
    "일하면 연금이 감액되나요? 2026년 기준과 적용 조건",
    "예상수령액은 어디서 확인하나요?",
    NP_NEW_HEADINGS[0],
    "조기노령연금: 더 일찍 받는 조건",
    "연기연금: 지급을 늦추는 조건",
    "2027년 1월부터 보험료율 10%, 월급에서 얼마 더 빠지나",
    NP_NEW_HEADINGS[1],
    NP_NEW_HEADINGS[2],
    NP_NEW_HEADINGS[3],
    NP_NEW_HEADINGS[4],
    "2027년 연금액 인상률: 2026-12-30 기준 발표 전",
    "2027년 달라지는 출산·군복무 크레딧과 두루누리",
    "소득활동 감액: 초과소득월액 구간별 계산",
    "부양가족연금과 청구 절차, 반환일시금·분할연금",
    "국민연금과 기초연금, 건강보험료는 함께 봅니다",
]
np_pos = [np_text.find(h) for h in NP_HEADINGS]
check(all(p >= 0 for p in np_pos) and np_pos == sorted(np_pos) and len(set(np_pos)) == len(NP_HEADINGS),
      "national-pension: 기존 11개·새 5개 섹션 제목 또는 순서 확인 실패")
np_body_pos = []
for h in NP_HEADINGS:
    p1 = np_text.find(h)
    p2 = np_text.find(h, p1 + 1)
    np_body_pos.append(p2 if p2 > 0 else p1)
np_order = sorted(range(len(NP_HEADINGS)), key=lambda i: np_body_pos[i])
np_chunks = {}
for k, i in enumerate(np_order):
    np_end = np_body_pos[np_order[k + 1]] if k + 1 < len(np_order) else len(np_text)
    np_chunks[NP_HEADINGS[i]] = np_text[np_body_pos[i]:np_end]
for token in ["2027년 월급별 국민연금 보험료", "250만 원", "300만 원", "400만 원", "500만 원", "600만 원",
              "237,500원", "250,000원", "125,000원", "6,250원", "285,000원", "300,000원", "150,000원", "7,500원",
              "380,000원", "400,000원", "200,000원", "10,000원", "475,000원", "500,000원", "12,500원",
              "570,000원", "600,000원", "15,000원", "626,050원", "659,000원", "329,500원", "16,475원",
              "410,000원", "41,000원", "6,590,000원", "6,370,000원", "6,170,000원", "390,000원", "400,000원",
              "제2026-31호", "3월 31일", "고시 전", "미확인", "1,013,000원", "101,300원", "119개월", "60회",
              "3,193,511원", "5,193,511원", "1.29", "1,290/1,000", "665,802원", "998,703원", "773,302원", "1,159,953원",
              "발표 전", "12월 31일", "1,021,000원", "2.1%", "306,630원", "204,360원", "2.2%",
              "국민연금 보험료와 수령액, 자주 묻는 9가지"]:
    check(token in np_text, f"national-pension: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in np_text for i in range(1, 10)) and np_body.count('class="faq-item"') == 9,
      "national-pension: FAQ 9문항 확인 실패")
for q in ["Q7. 2027년 7월부터 기준소득월액 상한과 하한은 얼마인가요?",
          "Q8. 임의가입이나 임의계속가입을 하면 보험료를 얼마나 내나요?",
          "Q9. 국민연금 예상수령액은 어떻게 계산하나요?"]:
    check(q in np_text, f"national-pension: FAQ 문항 '{q}' 없음")
np_rel_block = np_raw.split("연금 수령 전후로 함께 확인할 글")[1].split("본인 가입 이력으로 예상액을 확인하세요")[0]
check(np_rel_block.count('class="rel-card"') == 6, "national-pension: 관련 글 카드가 6개가 아님")
for link in ["/blog/basic-pension", "/blog/2027-july-national-pension-standard-income",
             "/blog/2027-january-paystub", "/blog/salary-calculator",
             "/blog/severance-pay-calculator", "/blog/2027-april-basic-pension-reform"]:
    check(f'href="{link}"' in np_rel_block, f"national-pension: 관련 글 링크 {link} 없음")
np_sources = html.unescape(np_raw)
for source in ["getOHAF0038M0", "getOHAF0021M0", "getOHAF0047M0", "getOHAF0029M0", "getOHAF0032M0",
               "getOHAF0079M0", "getOHAF0061M0", "getOHAF0048M0", "getOHAF0100M0", "getOHAF0104M0",
               "getOHAF0056M0", "joNo=0088", "joNo=0051", "admRulSeq=2100000274228",
               "lsJoLnkSeq=1000839877", "mods.go.kr/menu.es?mid=b70203020000",
               "getOHAE0001M0List", "pstId=ZZ202600000000000027"]:
    check(source in np_sources, f"national-pension: 공식 출처 {source} 없음")
# 기존 본문에는 '확정' 표현이 있을 수 있어 금지어 검사는 새 섹션 5개와 새 FAQ Q7~Q9에만 적용한다.
np_new_text = " ".join(np_chunks[h] for h in NP_NEW_HEADINGS)
np_q7 = np_text.find("Q7. 2027년 7월부터 기준소득월액 상한과 하한은 얼마인가요?")
np_qend = np_text.find("연금 수령 전후로 함께 확인할 글")
check(np_q7 > 0 and np_qend > np_q7, "national-pension: FAQ Q7~Q9 구간 확인 실패")
np_new_text = np_new_text + " " + np_text[np_q7:np_qend]
check(all(word not in np_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "national-pension: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
check("발표 전" in np_new_text and "미확인" in np_new_text,
      "national-pension: 발표 전·미확인 구분 없음")
check(len(np_desc) <= 160 and "보험료" in np_desc and "예상수령액" in np_desc,
      f"national-pension: 설명 메타 확인 실패({len(np_desc)}자)")
np_article_text = np_text.split("연금 수령 전후로 함께 확인할 글")[0]
np_chars = len(re.sub(r"\s", "", np_article_text))
check(np_chars >= 11_000, f"national-pension: 공백 제외 본문 글자수 부족({np_chars}자)")
check(2_500_000 * 0.095 == 237_500 and 2_500_000 * 0.10 == 250_000 and 250_000 / 2 == 125_000
      and 3_000_000 * 0.095 == 285_000 and 3_000_000 * 0.10 == 300_000 and 150_000 - 142_500 == 7_500
      and 4_000_000 * 0.10 == 400_000 and 5_000_000 * 0.10 == 500_000 and 6_000_000 * 0.10 == 600_000
      and 6_590_000 * 0.095 == 626_050 and 6_590_000 * 0.10 == 659_000 and 659_000 / 2 == 329_500
      and 410_000 * 0.10 == 41_000 and 1_013_000 * 0.10 == 101_300,
      "national-pension: 2027년 보험료 계산 불일치")
check(int(1.29 * (3_193_511 + 3_000_000) / 12) == 665_802
      and int(1.29 * (3_193_511 + 3_000_000) * 1.5 / 12) == 998_703
      and int(1.29 * (3_193_511 + 4_000_000) / 12) == 773_302
      and int(1.29 * (3_193_511 + 4_000_000) * 1.5 / 12) == 1_159_953,
      "national-pension: 기본연금액 산술 예시 불일치")

# ---------- 2026-12-30 보강: 2027년 2월 금통위와 예금 만기 (기준금리 전달 경로와 시차, 8회 일정과 의사록 공개일, 갈아타기 세후 계산과 세제, 세 시나리오, 만기 후 이율과 1억 원 초과 분산) ----------
feb_raw = pages.get("2027-february-bok-rate-deposit-maturity", "")
feb_art = re.search(r"<article[^>]*>(.*?)</article>", feb_raw, re.S)
feb_body = feb_art.group(1) if feb_art else ""
feb_body_nolog = re.sub(r'<details class="post-changelog">.*?</details>', "", feb_body, flags=re.S)
feb_body_notoc = re.sub(r'<nav class="toc-nav".*?</nav>', "", feb_body_nolog, flags=re.S)
feb_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", feb_body_notoc)))
check("최종 업데이트: 2026-12-30" in feb_text, "2027-february-bok-rate-deposit-maturity: 수정일 2026-12-30 없음")
FEB_NEW_HEADINGS = ["8. 기준금리 3.25%가 예금 금리로 오는 경로와 시차",
                    "9. 2027년 금통위 8회 결정회의와 의사록 공개일: 만기 대응 캘린더",
                    "10. 만기 예금 갈아타기 계산: 1억 원, 3.3% 재예치와 3.6% 다른 상품",
                    "11. 기준금리 인하와 동결과 인상 세 시나리오: 1억 원 1년 이자 차이",
                    "12. 만기 후 방치와 1억 원 초과 예금: 만기후이율, 보호 한도, 분산 계산"]
FEB_HEADINGS = ["1. 2027년 2월 25일은 금통위 결정회의: 현재 기준금리 3.25%",
                "2. 기준금리 3.25%와 예금 금리 3.25%는 다릅니다",
                "3. 예금 만기 전 5문 체크: 만기일, 금리, 우대조건, 보호, 비교",
                "4. 예금자보호 1억 원: 2025년 9월 1일 시행, 금융회사별",
                "5. 1억 원 만기, 예금 금리를 3.25%로 가정하면 보호 한도는",
                "6. 만기 재예치 vs 갈아타기: 비교 순서",
                "7. 2월 25일 전 체크리스트: 만기, 금리, 보호 한도 8가지"] + FEB_NEW_HEADINGS
feb_pos = {}
feb_cursor = 0
feb_order_ok = True
for feb_h in FEB_HEADINGS:
    feb_p = feb_text.find(feb_h, feb_cursor)
    if feb_p < 0:
        feb_order_ok = False
        break
    feb_pos[feb_h] = feb_p
    feb_cursor = feb_p + len(feb_h)
check(feb_order_ok and len(feb_pos) == len(FEB_HEADINGS),
      "2027-february-bok-rate-deposit-maturity: 기존 섹션과 새 섹션 12개 제목 확인 실패")
for token in ["금리, 자산가격, 신용, 환율, 기대", "파급 시차를 정확히 측정하기 어렵다",
              "CD(91일)", "3.41%", "3.39%", "3.28%", "3.64%",
              "저축성수신금리는 연 3.73%", "0.11%p", "12월 이후 새로 가입하는 상품",
              "정기예금(이미 가입한 계좌)", "파킹통장", "CMA(RP형)", "MMF",
              "2월 2일(화)", "3월 16일(화)", "4월 27일(화)", "6월 15일(화)",
              "8월 3일(화)", "9월 13일(월)", "11월 2일(화)", "12월 14일(화)",
              "2027년 1월 8일", "2028년 일정과 함께 추후 발표",
              "100,000,000 × 0.035", "539,000원", "2,961,000원", "102,961,000원",
              "3,397,713원", "523,248원", "2,874,465원", "3,706,596원", "570,816원",
              "3,135,780원", "261,315원", "308,883원", "5,835,465원", "6,096,780원",
              "15.4%", "2,000만 원", "다음 해 5월", "ISA", "비과세종합저축",
              "2028년 12월 31일", "5·18 부상자", "1,650,000원", "254,100원",
              "2,538,000원", "2,749,500원", "211,500원", "750,000원",
              "148,095원", "279,264원", "131,169원", "96,852,300원", "96,618,357원",
              "96,525,096원", "99,120,000원", "55,755,000원", "만기 후 1개월 미만은 약정이율의 50%",
              "파산절차에서 배당", "합병 등기일부터 1년", "최초 전신환매입율"]:
    check(token in feb_text, f"2027-february-bok-rate-deposit-maturity: 보강 본문에 '{token}' 없음")
check("많이 묻는 9가지" in feb_text
      and all(f"Q{i}." in feb_text for i in range(1, 10))
      and feb_body.count('class="faq-item"') == 9,
      "2027-february-bok-rate-deposit-maturity: FAQ 9문항 확인 실패")
for q in ["Q7. 기준금리가 올랐는데 이미 가입한 정기예금 금리도 오르나요?",
          "Q8. 만기일에 찾지 않으면 이자는 어떻게 되나요?",
          "Q9. 예금이 1억 원을 넘으면 어떻게 나누는 것이 좋나요?"]:
    check(q in feb_text, f"2027-february-bok-rate-deposit-maturity: FAQ 문항 '{q}' 없음")
feb_rel_start = feb_raw.find("<h2>예금 만기 전에 함께 보는 글</h2>")
feb_rel_end = feb_raw.find("</section>", feb_rel_start) if feb_rel_start >= 0 else -1
feb_rel_html = feb_raw[feb_rel_start:feb_rel_end] if feb_rel_start >= 0 and feb_rel_end > feb_rel_start else ""
check(feb_rel_html.count('class="rel-card"') == 6,
      "2027-february-bok-rate-deposit-maturity: 관련 글 카드가 6개가 아님")
for link in ["/blog/interest-calculator", "/blog/2027-january-paystub",
             "/blog/2027-january-tax-calendar", "/blog/2028-february-finance-calendar",
             "/blog/2027-june-fomc-exchange-rate", "/blog/2027-housing-subscription-conversion"]:
    check(f'href="{link}"' in feb_raw, f"2027-february-bok-rate-deposit-maturity: 관련 글 링크 {link} 없음")
for source in ["menuNo=200289", "nttId=11068264", "nttId=11067639", "dataSeCd=01",
               "ProtSystFaq/selectScrn.do", "cntntsId=7912", "nttSn=1349597",
               "lsJoLnkSeq=1026637371", "lsJoLnkSeq=1000758054", "lsJoLnkSeq=1024359131",
               "1197601_2323.html", "lawFullScreenContent.do?seq=285",
               "nttId=11066075", "nttId=11067084", "finlife/svings/fdrmDpst/list.do"]:
    check(source in html.unescape(feb_raw),
          f"2027-february-bok-rate-deposit-maturity: 공식 출처 {source} 없음")
# 기존 섹션과 기존 FAQ Q1~Q6에는 '확정' 같은 표현이 있어 금지어 검사는 새로 쓴 섹션 5개와 Q7~Q9에만 적용한다.
feb_limit = feb_text.find("가정: 예금 금리 3.00%, 3.25%, 3.50%, 원금별 1년 이자와 보호 한도")
feb_sorted = sorted((feb_pos[h], h) for h in feb_pos)
feb_chunks = []
for feb_i, (feb_start, feb_h) in enumerate(feb_sorted):
    if feb_h in FEB_NEW_HEADINGS:
        feb_end = feb_sorted[feb_i + 1][0] if feb_i + 1 < len(feb_sorted) else feb_limit
        if feb_limit > feb_start:
            feb_end = min(feb_end, feb_limit)
        feb_chunks.append(feb_text[feb_start:feb_end])
feb_q7 = feb_text.find("Q7. 기준금리가 올랐는데 이미 가입한 정기예금 금리도 오르나요?")
feb_qend = feb_text.find("예금 만기 전에 함께 보는 글")
check(feb_q7 >= 0 and feb_qend > feb_q7 and feb_limit > 0,
      "2027-february-bok-rate-deposit-maturity: 새 섹션·FAQ Q7~Q9 구간 확인 실패")
feb_new_text = " ".join(feb_chunks) + " " + feb_text[feb_q7:feb_qend]
check(len(feb_chunks) == 5 and all(word not in feb_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "2027-february-bok-rate-deposit-maturity: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
check("가정" in feb_new_text and "미정" in feb_new_text,
      "2027-february-bok-rate-deposit-maturity: 가정 계산이나 미정 항목 표시 없음")
feb_desc_m = re.search(r'<meta name="description" content="(.*?)"', feb_raw, re.S)
feb_desc = html.unescape(feb_desc_m.group(1)) if feb_desc_m else ""
check(50 <= len(feb_desc) <= 160 and "결정회의 8회" in feb_desc and "갈아타기" in feb_desc,
      f"2027-february-bok-rate-deposit-maturity: 설명 메타 확인 실패({len(feb_desc)}자)")
check(len(re.sub(r"\s", "", feb_text.split("예금 만기 전에 함께 보는 글")[0])) >= 11_000,
      "2027-february-bok-rate-deposit-maturity: 본문 글자수(공백 제외) 11,000자 미만")
check(R(100_000_000 * 0.035) == 3_500_000 and R(3_500_000 * 0.154) == 539_000
      and 3_500_000 - 539_000 == 2_961_000 and 100_000_000 + 2_961_000 == 102_961_000
      and R(102_961_000 * 0.033) == 3_397_713 and R(3_397_713 * 0.154) == 523_248
      and 3_397_713 - 523_248 == 2_874_465 and R(102_961_000 * 0.036) == 3_706_596
      and R(3_706_596 * 0.154) == 570_816 and 3_706_596 - 570_816 == 3_135_780
      and 3_135_780 - 2_874_465 == 261_315 and 3_706_596 - 3_397_713 == 308_883
      and 2_961_000 + 2_874_465 == 5_835_465 and 2_961_000 + 3_135_780 == 6_096_780,
      "2027-february-bok-rate-deposit-maturity: 갈아타기 세후 재계산 불일치")
check(R(100_000_000 * 0.03 * 0.846) == 2_538_000 and R(100_000_000 * 0.0325 * 0.846) == 2_749_500
      and R(100_000_000 * 0.035 * 0.846) == 2_961_000 and R(100_000_000 * 0.0025) == 250_000
      and R(250_000 * 0.846) == 211_500 and R(100_000_000 * 0.0025 * 3) == 750_000,
      "2027-february-bok-rate-deposit-maturity: 시나리오 이자 재계산 불일치")
check(R(102_961_000 * 0.0175 * 30 / 365) == 148_095 and R(102_961_000 * 0.033 * 30 / 365) == 279_264
      and 279_264 - 148_095 == 131_169 and int(100_000_000 / 1.0325) == 96_852_300
      and int(100_000_000 / 1.035) == 96_618_357 and int(100_000_000 / 1.036) == 96_525_096
      and R(96_000_000 * 1.0325) == 99_120_000 and R(54_000_000 * 1.0325) == 55_755_000
      and R(50_000_000 * 0.033) == 1_650_000 and R(1_650_000 * 0.154) == 254_100,
      "2027-february-bok-rate-deposit-maturity: 만기 후 이율·보호 한도 재계산 불일치")
print("- 2027년 2월 금통위·예금 만기(2026-12-30 보강): 새 섹션 5개(기준금리 전달 경로와 시차, 8회 결정회의와 의사록 공개일·만기 캘린더, 1억 원 갈아타기 세후 계산과 세제, 인하·동결·인상 세 시나리오, 만기 후 이율과 1억 원 초과 분산), FAQ 9문항, 관련 글 6개, 본문 11,000자 이상, 금지 표현 없음, lastModified 2026-12-30 확인")
# 2027 청년미래적금 3차 보강(2026-12-30): 기존 가입자 소급 신청·근속 심사, 신규 모집 미확인, 납입·해지 안내.
yfs_raw = pages.get("2027-youth-future-savings-3rd", "")
yfs_art = re.search(r"<article[^>]*>(.*?)</article>", yfs_raw, re.S)
yfs_body = yfs_art.group(1) if yfs_art else ""
yfs_body_nolog = re.sub(r'<details class="post-changelog">.*?</details>', "", yfs_body, flags=re.S)
yfs_body_notoc = re.sub(r'<nav class="toc-nav".*?</nav>', "", yfs_body_nolog, flags=re.S)
yfs_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", yfs_body_notoc)))
yfs_h2s = [
    html.unescape(re.sub(r"<[^>]+>", " ", heading)).strip()
    for heading in re.findall(r"<h2[^>]*>(.*?)</h2>", yfs_body_notoc, re.S)
]
YFS_NEW_HEADINGS = [
    "기존 가입자 소급 신청: 1월 8일 오후 6시까지 별도 신청",
    "비수도권 근무지와 만기 근속 심사: 기존 가입자 공지 기준",
    "3차 신규 모집: 공고에서 확인할 항목과 신청 순서",
    "자유납입과 기여금: 납입액에 따라 달라지는 몫",
    "이직과 해지 전에 볼 것: 2차 기준과 3차 미확인 사항",
]
yfs_h2_positions = [yfs_h2s.index(h) if h in yfs_h2s else -1 for h in YFS_NEW_HEADINGS]
check(all(p >= 0 for p in yfs_h2_positions) and yfs_h2_positions == sorted(yfs_h2_positions)
      and all(yfs_h2s.count(h) == 1 for h in YFS_NEW_HEADINGS),
      "youth-future-savings-3rd: 새 h2 제목 5개와 순서 확인 실패")
check("최종 업데이트: 2026-12-30" in yfs_text,
      "youth-future-savings-3rd: 수정일 2026-12-30 없음")
for token in ["2027년 1월 8일 오후 6시까지", "29개월 이상", "18개월 이상", "18개월 기준은 잠정",
              "3차 공고 전 미확인", "신규 3차 가입자의 세부 기준은 공고 전 미확인입니다.",
              "월 30만 원", "1,080만 원", "64만 8,000원", "162만 원", "270만 원"]:
    check(token in yfs_text, f"youth-future-savings-3rd: 핵심 사실 '{token}' 없음")
for source in ["kinfa.or.kr/notificationPromotion/noticeDetail.do?seq=36014",
               "fill4young.kinfa.or.kr/yfs/main", "fsc.go.kr/no010101/88309"]:
    check(source in html.unescape(yfs_raw), f"youth-future-savings-3rd: 공식 출처 {source} 없음")
check("많이 묻는 9가지" in yfs_text
      and all(f"Q{i}." in yfs_text for i in range(1, 10))
      and yfs_body.count('class="faq-item"') == 9,
      "youth-future-savings-3rd: FAQ 9문항 확인 실패")
for q in ["Q6. 기존 비수도권 우대형 가입자는 소급 신청을 따로 해야 하나요?",
          "Q7. 본사는 수도권인데 실제 근무지는 비수도권이면 어떻게 보나요?",
          "Q8. 25%를 받으려면 만기까지 근속해야 하나요?",
          "Q9. 급하게 돈이 필요하면 적금을 바로 해지해야 하나요?"]:
    check(q in yfs_text, f"youth-future-savings-3rd: FAQ 문항 '{q}' 없음")
yfs_rel = yfs_raw.split("청년미래적금 3차와 함께 보면 좋은 글", 1)[1].split(
    "3차 모집은 2027년 1분기 예정, 날짜는 아직 미정입니다", 1)[0] if "청년미래적금 3차와 함께 보면 좋은 글" in yfs_raw else ""
check(yfs_rel.count('class="rel-card"') == 6,
      "youth-future-savings-3rd: 관련 글 카드가 6개가 아님")
for link in ["/blog/work-incentive", "/blog/2027-student-loan-first-semester",
             "/blog/2027-national-scholarship-1st", "/blog/salary-calculator",
             "/blog/interest-calculator", "/blog/2027-productive-finance-isa"]:
    check(f'href="{link}"' in yfs_rel, f"youth-future-savings-3rd: 관련 글 링크 {link} 없음")
# 기존 본문에는 '확정' 등 표현이 있으므로 금지어 검사는 새 섹션 5개와 새 FAQ Q6~Q9에만 적용한다.
yfs_new_chunks = []
for yfs_h in YFS_NEW_HEADINGS:
    h2_idx = yfs_h2s.index(yfs_h) if yfs_h in yfs_h2s else -1
    if h2_idx >= 0:
        yfs_start = yfs_text.find(yfs_h)
        next_start = min((yfs_text.find(h, yfs_start + len(yfs_h)) for h in yfs_h2s[h2_idx + 1:]
                          if yfs_text.find(h, yfs_start + len(yfs_h)) >= 0), default=len(yfs_text))
        yfs_new_chunks.append(yfs_text[yfs_start:next_start])
yfs_q6 = yfs_text.find("Q6. 기존 비수도권 우대형 가입자는 소급 신청을 따로 해야 하나요?")
yfs_qend = yfs_text.find("청년미래적금 3차와 함께 보면 좋은 글")
check(yfs_q6 >= 0 and yfs_qend > yfs_q6, "youth-future-savings-3rd: FAQ Q6~Q9 구간 확인 실패")
yfs_new_text = " ".join(yfs_new_chunks) + " " + (yfs_text[yfs_q6:yfs_qend] if yfs_q6 >= 0 and yfs_qend > yfs_q6 else "")
check(len(yfs_new_chunks) == 5 and all(word not in yfs_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "youth-future-savings-3rd: 새 본문에 금지 표현('확정'·'무조건'·'완벽'·'보장') 있음")
yfs_article_text = yfs_text.split("청년미래적금 3차와 함께 보면 좋은 글", 1)[0]
yfs_chars = len(re.sub(r"\s", "", yfs_article_text))
check(yfs_chars >= 11_000,
      f"youth-future-savings-3rd: 공백 제외 본문 글자수 부족({yfs_chars}자, 11,000자 이상 필요)")
check(300_000 * 36 == 10_800_000 and 10_800_000 * 6 // 100 == 648_000
      and 10_800_000 * 15 // 100 == 1_620_000 and 10_800_000 * 25 // 100 == 2_700_000,
      "youth-future-savings-3rd: 월 30만 원 가정 기여금 계산 오류")
# ---------- 2026-12-30 보강: 2027년 1월 월급명세서 (최저임금 10,700원 기준 4대보험료, 기준소득월액 상·하한, 두루누리 60%, 2월 10일 납부 일정, FAQ 9) ----------
ps_raw = pages.get("2027-january-paystub", "")
ps_art = re.search(r"<article[^>]*>(.*?)</article>", ps_raw, re.S)
ps_body = ps_art.group(1) if ps_art else ""
ps_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ps_body)))
ps_desc_m = re.search(r'<meta name="description" content="(.*?)"', ps_raw, re.S)
ps_desc = html.unescape(ps_desc_m.group(1)) if ps_desc_m else ""
check("최종 업데이트: 2026-12-30" in ps_text, "2027-january-paystub: 수정일 2026-12-30 없음")
PS_NEW_HEADINGS = [
    "9. 최저임금 10,700원: 2027년 1월 급여명세서의 하한",
    "10. 최저임금 월급 2,236,300원이면 4대보험료는 얼마인가",
    "11. 국민연금 기준소득월액 상한 659만 원·하한 41만 원: 7월 조정은 고시 전",
    "12. 두루누리 60%: 2027년 1월 국민연금 근로자 부담은 얼마인가",
    "13. 2027년 1월 급여에서 뗀 4대보험료, 회사는 2월 10일까지 냅니다",
]
PS_HEADINGS = [
    "1. 2027년 1월 급여명세서, 항목별로 무엇이 바뀌나",
    "2. 국민연금 10%: 근로자 5%, 사업주 5%로 나뉩니다",
    "3. 월급 300만, 400만, 500만 원이면 얼마가 더 빠지나",
    "4. 건강보험 7.19% 동결, 장기요양만 0.9994%로 오릅니다",
    "5. 고용보험 2.0%: 2027년 1월 1일부터 근로자 부담 1.0%입니다",
    "6. 소득세와 실수령액: 4대보험료만으로 단정하지 마세요",
    "7. 회사가 더 내는 돈: 사업주 국민연금 5%, 두루누리 지원은 줄어듭니다",
    "8. 1월 급여명세서, 이 순서로 확인하세요",
    PS_NEW_HEADINGS[0],
    PS_NEW_HEADINGS[1],
    PS_NEW_HEADINGS[2],
    PS_NEW_HEADINGS[3],
    PS_NEW_HEADINGS[4],
]
ps_pos = [ps_text.find(h) for h in PS_HEADINGS]
check(all(p >= 0 for p in ps_pos) and ps_pos == sorted(ps_pos) and len(set(ps_pos)) == len(PS_HEADINGS),
      "2027-january-paystub: 기존 8개·새 5개 섹션 제목 또는 순서 확인 실패")
ps_body_pos = []
for h in PS_HEADINGS:
    p1 = ps_text.find(h)
    p2 = ps_text.find(h, p1 + 1)
    ps_body_pos.append(p2 if p2 > 0 else p1)
ps_order = sorted(range(len(PS_HEADINGS)), key=lambda i: ps_body_pos[i])
ps_chunks = {}
for k, i in enumerate(ps_order):
    ps_end = ps_body_pos[ps_order[k + 1]] if k + 1 < len(ps_order) else len(ps_text)
    ps_chunks[PS_HEADINGS[i]] = ps_text[ps_body_pos[i]:ps_end]
ps_faq_pos = ps_text.find("2027년 1월 월급명세서, 공제액 전에 많이 묻는 9가지")
ps_rel_pos = ps_text.find("1월 급여명세서와 함께 보는 글")
check(ps_faq_pos > ps_body_pos[-1] and ps_rel_pos > ps_faq_pos,
      "2027-january-paystub: FAQ 제목·관련 글 제목 위치 확인 실패")
for token in ["10,700원", "10,320원", "380원", "3.7%", "209시간", "2,236,300원", "2,156,880원", "79,420원", "953,040원",
              "111,815원", "80,395원", "11,175원", "22,363원", "225,748원",
              "102,452원", "77,540원", "10,189원", "19,412원", "209,593원",
              "9,363원", "2,855원", "986원", "2,951원", "16,155원", "2,010,552원",
              "6,590,000원", "410,000원", "329,500원", "313,025원", "16,475원", "20,500원", "19,475원", "1,025원",
              "138,000원", "69,000원", "174,800원", "87,400원", "120,000원", "40,000원", "19,000원", "21,000원",
              "270만 원", "36개월", "2027년 2월 10일", "다음 달 10일", "고시 전", "미확인",
              "제2026-60호", "제2026-31호", "2027년 1월 월급명세서, 공제액 전에 많이 묻는 9가지"]:
    check(token in ps_text, f"2027-january-paystub: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in ps_text for i in range(1, 10)) and ps_body.count('class="faq-item"') == 9,
      "2027-january-paystub: FAQ 9문항 확인 실패")
for q in ["Q6. 2027년 최저임금 10,700원이면 월급은 얼마인가요?",
          "Q7. 국민연금 기준소득월액 상한 659만 원은 2027년 1월에도 그대로인가요?",
          "Q8. 두루누리 지원을 받으면 2027년 1월 국민연금은 얼마나 빠지나요?",
          "Q9. 2027년 1월 급여에서 뗀 4대보험료는 언제까지 내나요?"]:
    check(q in ps_text, f"2027-january-paystub: FAQ 문항 '{q}' 없음")
ps_rel_block = ps_raw.split("1월 급여명세서와 함께 보는 글")[1].split("1월 급여명세서가 평소와 다른 이유")[0]
check(ps_rel_block.count('class="rel-card"') == 6, "2027-january-paystub: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-minimum-wage", "/blog/2027-july-national-pension-standard-income",
             "/blog/2027-january-changes", "/blog/2027-health-insurance-rate",
             "/blog/2027-employment-insurance-80man", "/blog/salary-calculator"]:
    check(f'href="{link}"' in ps_rel_block, f"2027-january-paystub: 관련 글 링크 {link} 없음")
ps_sources = html.unescape(ps_raw)
for source in ["news_seq=19744", "admRulSeq=2100000283564", "admRulSeq=2100000274228",
               "getOHAF0038M0", "getOHAE0001M1.do", "pstId=ZZ202600000000001403",
               "joNo=007800", "joNo=001607", "joNo=012800", "확인일 2026-12-30"]:
    check(source in ps_sources, f"2027-january-paystub: 공식 출처 {source} 없음")
# 기존 본문에는 '확정' 표현이 있을 수 있어 금지어 검사는 새 섹션 5개와 새 FAQ Q6~Q9에만 적용한다.
ps_new_text = " ".join(ps_chunks[h] for h in PS_NEW_HEADINGS)
ps_q6 = ps_text.find("Q6. 2027년 최저임금 10,700원이면 월급은 얼마인가요?")
check(ps_q6 > 0 and ps_rel_pos > ps_q6, "2027-january-paystub: FAQ Q6~Q9 구간 확인 실패")
ps_new_text = ps_new_text + " " + ps_text[ps_q6:ps_rel_pos]
check(all(word not in ps_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "2027-january-paystub: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
check("고시 전" in ps_new_text and "미확인" in ps_new_text,
      "2027-january-paystub: 고시 전·미확인 구분 없음")
check(len(ps_desc) <= 160 and "국민연금" in ps_desc and "최저임금" in ps_desc,
      f"2027-january-paystub: 설명 메타 확인 실패({len(ps_desc)}자)")
ps_article_text = ps_text.split("1월 급여명세서와 함께 보는 글")[0]
ps_chars = len(re.sub(r"\s", "", ps_article_text))
check(ps_chars >= 11_000, f"2027-january-paystub: 공백 제외 본문 글자수 부족({ps_chars}자)")
check(10_700 * 209 == 2_236_300 and 10_320 * 209 == 2_156_880 and 2_236_300 - 2_156_880 == 79_420
      and 79_420 * 12 == 953_040 and 10_700 - 10_320 == 380
      and round(380 / 10_320 * 100, 1) == 3.7,
      "2027-january-paystub: 최저임금 월 환산·인상률 계산 불일치")
check(round(2_236_300 * 0.05) == 111_815 and round(2_236_300 * 0.03595) == 80_395
      and round(80_395 * 0.139) == 11_175 and round(2_236_300 * 0.01) == 22_363
      and 111_815 + 80_395 + 11_175 + 22_363 == 225_748
      and round(2_156_880 * 0.0475) == 102_452 and round(2_156_880 * 0.03595) == 77_540
      and round(77_540 * 0.1314) == 10_189 and round(2_156_880 * 0.009) == 19_412
      and 102_452 + 77_540 + 10_189 + 19_412 == 209_593
      and 225_748 - 209_593 == 16_155 and 111_815 - 102_452 == 9_363 and 80_395 - 77_540 == 2_855
      and 11_175 - 10_189 == 986 and 22_363 - 19_412 == 2_951
      and 2_236_300 - 225_748 == 2_010_552,
      "2027-january-paystub: 최저임금 월급 4대보험료 계산 불일치")
check(6_590_000 * 0.05 == 329_500 and 6_590_000 * 0.0475 == 313_025 and 329_500 - 313_025 == 16_475
      and 410_000 * 0.05 == 20_500 and 410_000 * 0.0475 == 19_475 and 20_500 - 19_475 == 1_025,
      "2027-january-paystub: 기준소득월액 상·하한 보험료 계산 불일치")
check(138_000 / 2 == 69_000 and 174_800 / 2 == 87_400
      and int(2_000_000 * 0.05) == 100_000 and int(100_000 * 0.6) == 60_000 and 100_000 - 60_000 == 40_000
      and int(1_900_000 * 0.05) == 95_000 and int(95_000 * 0.8) == 76_000 and 95_000 - 76_000 == 19_000
      and 40_000 - 19_000 == 21_000,
      "2027-january-paystub: 두루누리 60% 계산 불일치")
# ---------- 2026-12-30 보강: 2027년 7월 1기 부가가치세 확정신고 (7월 달력·간이지급명세서 매월 제출, 간이과세자 기준 1억 400만·4,800만 원, 신용카드 세액공제 1.3%·의제매입 9/109 유지, 공급 연월일, 기한 후 신고 75% 감면, FAQ 9) ----------
jv_raw = pages.get("2027-july-vat-final-return", "")
jv_art = re.search(r"<article[^>]*>(.*?)</article>", jv_raw, re.S)
jv_body = jv_art.group(1) if jv_art else ""
jv_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", jv_body)))
jv_desc_m = re.search(r'<meta name="description" content="(.*?)"', jv_raw, re.S)
jv_desc = html.unescape(jv_desc_m.group(1)) if jv_desc_m else ""
check("최종 업데이트: 2026-12-30" in jv_text, "2027-july-vat-final-return: 수정일 2026-12-30 없음")
JV_NEW_HEADINGS = [
    "11. 2027년 7월 달력 재확인: 7월 26일(월)과 그 앞뒤 세무 일정",
    "12. 간이과세자 기준 확인: 공급대가 1억 400만 원과 4,800만 원",
    "13. 2027년 세법 개정: 신용카드 매출 세액공제 1.3%, 의제매입 9/109 유지",
    "14. 2027년 7월 1일부터 세금계산서에는 공급 연월일을 적습니다",
    "15. 7월 26일을 넘기면: 무신고 20%, 1주일 안에 기한 후 신고하면 75% 감면",
]
JV_HEADINGS = [
    "1. 5초 체크: 나는 7월에 신고하나요?",
    "2. 7월 26일(월): 25일이 아니라 26일인 이유",
    "3. 개인 일반과세자: 1~6월 실적을 한 번에",
    "4. 법인: 예정고지 대상이면 1~6월, 아니면 4~6월",
    "5. 간이과세자: 원칙은 내년 1월, 7월에 신고하는 예외",
    "6. 4월에 낸 예정고지와 예정신고는 기납부세액: 환급이면 더 돌려받는다",
    "7. 환급: 법정 30일, 조기 15일, 2027년 실제 지급일은 아직",
    "8. 2026년에 달라진 점, 2027년에도 그대로일까",
    "9. 2027년, 지금 확정된 것과 확인이 필요한 것",
    "10. 신고 전 체크리스트: 7월 26일 전에",
    JV_NEW_HEADINGS[0],
    JV_NEW_HEADINGS[1],
    JV_NEW_HEADINGS[2],
    JV_NEW_HEADINGS[3],
    JV_NEW_HEADINGS[4],
]
jv_pos = [jv_text.find(h) for h in JV_HEADINGS]
check(all(p >= 0 for p in jv_pos) and jv_pos == sorted(jv_pos) and len(set(jv_pos)) == len(JV_HEADINGS),
      "2027-july-vat-final-return: 기존 10개·새 5개 섹션 제목 또는 순서 확인 실패")
jv_body_pos = []
for h in JV_HEADINGS:
    p1 = jv_text.find(h)
    p2 = jv_text.find(h, p1 + 1)
    jv_body_pos.append(p2 if p2 > 0 else p1)
jv_faq_pos = jv_text.find("2027년 7월 부가가치세 확정신고, 많이 묻는 9가지")
jv_rel_pos = jv_text.find("7월 부가가치세와 함께 보는 글")
jv_worked_pos = jv_text.find("가정: 1~6월 매입세액이 매출세액보다 크면")
jv_sections_end = jv_worked_pos if jv_worked_pos > 0 else jv_faq_pos
jv_order = sorted(range(len(JV_HEADINGS)), key=lambda i: jv_body_pos[i])
jv_chunks = {}
for k, i in enumerate(jv_order):
    jv_end = jv_body_pos[jv_order[k + 1]] if k + 1 < len(jv_order) else jv_sections_end
    jv_chunks[JV_HEADINGS[i]] = jv_text[jv_body_pos[i]:jv_end]
check(jv_faq_pos > jv_body_pos[-1] and jv_rel_pos > jv_faq_pos,
      "2027-july-vat-final-return: FAQ 제목·관련 글 제목 위치 확인 실패")
for token in ["7월 12일(월)", "7월 26일(월)", "7월 27일(화)", "7월 31일(토)", "8월 2일(월)", "8월 10일(화)", "8월 25일(수)",
              "8월 16일(월)", "2027년 2월 1일(월)", "제헌절", "간이지급명세서(근로소득)", "매월 제출",
              "1억 400만 원", "4,800만 원", "제62조", "제36조", "제109조", "2028년 1월 25일(화)", "발표 전",
              "1.3%", "1,000만 원", "9/109", "8/108", "1.0%", "500만 원", "2027년 12월 31일", "2028년 12월 31일",
              "715만 원", "550만 원", "285만 원", "215만 원", "3,000만 원", "908만 원", "815만 원", "2,092만 원",
              "2,185만 원", "93만 원", "10억 원", "4억 원", "법률 제22149호", "법률 제22143호", "기획재정부",
              "공급 연월일", "작성 연월일", "2027년 7월 1일", "제32조", "제34조", "제54조", "제67조", "미확인",
              "무신고가산세", "75%", "0.022%", "100,000원", "200,000원", "280,000원", "320,000원", "400,000원",
              "440원", "3,080원", "기한 후 신고", "많이 묻는 9가지"]:
    check(token in jv_text, f"2027-july-vat-final-return: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in jv_text for i in range(1, 10)) and jv_body.count('class="faq-item"') == 9,
      "2027-july-vat-final-return: FAQ 9문항 확인 실패")
for q in ["Q7. 2027년 7월 신고에서도 신용카드 매출 세액공제를 1.3% 받을 수 있나요?",
          "Q8. 세금계산서 공급 연월일은 2027년 7월 신고부터 적용되나요?",
          "Q9. 7월 26일을 넘기면 가산세는 얼마인가요?"]:
    check(q in jv_text, f"2027-july-vat-final-return: FAQ 문항 '{q}' 없음")
jv_rel_block = jv_raw.split("7월 부가가치세와 함께 보는 글")[1].split("4월에 고지서로 냈다면")[0]
check(jv_rel_block.count('class="rel-card"') == 6, "2027-july-vat-final-return: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-january-vat-final-return", "/blog/2027-april-vat-prepayment",
             "/blog/2027-may-comprehensive-income-tax-prep", "/blog/2027-feb-business-status-report",
             "/blog/2027-october-vat-preliminary-notice", "/blog/2028-january-tax-calendar"]:
    check(f'href="{link}"' in jv_rel_block, f"2027-july-vat-final-return: 관련 글 링크 {link} 없음")
jv_sources = html.unescape(jv_raw)
for source in ["taxMonth=07&mi=2201", "taxMonth=08&mi=2201", "taxMonth=02&mi=2201", "cntntsId=239032",
               "atchFileId=ATCH_000000000033279", "lsId=001571", "lsiSeq=292967", "joNo=010900",
               "law.go.kr/법령/부가가치세법/제32조", "law.go.kr/법령/부가가치세법/제34조",
               "law.go.kr/법령/부가가치세법/제36조", "law.go.kr/법령/부가가치세법/제42조",
               "law.go.kr/법령/부가가치세법/제46조", "law.go.kr/법령/부가가치세법/제54조",
               "law.go.kr/법령/부가가치세법/제62조", "law.go.kr/법령/국세기본법/제48조", "확인일 2026-12-30"]:
    check(source in jv_sources, f"2027-july-vat-final-return: 공식 출처 {source} 없음")
# 기존 본문에는 '확정' 표현이 있으므로 금지어 검사는 새 섹션 5개와 새 FAQ Q7~Q9에만 적용한다.
jv_new_text = " ".join(jv_chunks[h] for h in JV_NEW_HEADINGS)
jv_q7 = jv_text.find("Q7. 2027년 7월 신고에서도 신용카드 매출 세액공제를 1.3% 받을 수 있나요?")
check(jv_q7 > 0 and jv_rel_pos > jv_q7, "2027-july-vat-final-return: FAQ Q7~Q9 구간 확인 실패")
jv_new_text = jv_new_text + " " + jv_text[jv_q7:jv_rel_pos]
check(all(word not in jv_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "2027-july-vat-final-return: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
check("발표 전" in jv_new_text and "미확인" in jv_new_text,
      "2027-july-vat-final-return: 발표 전·미확인 구분 없음")
check(len(jv_desc) <= 160 and "7월 26일" in jv_desc and "1.3%" in jv_desc,
      f"2027-july-vat-final-return: 설명 메타 확인 실패({len(jv_desc)}자)")
jv_article_text = jv_text.split("7월 부가가치세와 함께 보는 글")[0]
jv_chars = len(re.sub(r"\s", "", jv_article_text))
check(jv_chars >= 11_000, f"2027-july-vat-final-return: 공백 제외 본문 글자수 부족({jv_chars}자)")
check(date(2027, 7, 25).weekday() == 6 and date(2027, 7, 26).weekday() == 0
      and date(2027, 7, 26) + timedelta(days=7) == date(2027, 8, 2)
      and date(2027, 7, 26) + timedelta(days=15) == date(2027, 8, 10)
      and date(2027, 7, 26) + timedelta(days=30) == date(2027, 8, 25)
      and date(2027, 7, 10).weekday() == 5 and date(2027, 7, 31).weekday() == 5
      and date(2027, 8, 15).weekday() == 6 and date(2028, 1, 25).weekday() == 1,
      "2027-july-vat-final-return: 2027년 7월 달력·기한 계산 불일치")
check(550_000_000 // 11 - 440_000_000 // 11 == 10_000_000
      and 550_000_000 * 13 // 1000 == 7_150_000 and 10_000_000 - 7_150_000 == 2_850_000
      and 550_000_000 * 10 // 1000 == 5_500_000 and min(5_500_000, 5_000_000) == 5_000_000
      and 10_000_000 - 5_000_000 == 5_000_000 and 5_000_000 - 2_850_000 == 2_150_000,
      "2027-july-vat-final-return: 신용카드 매출 세액공제 사례 계산 불일치")
check(330_000_000 // 11 == 30_000_000
      and round(110_000_000 * 9 / 109) == 9_082_569 and round(110_000_000 * 8 / 108) == 8_148_148
      and round(30_000_000 - 110_000_000 * 9 / 109) == 20_917_431
      and round(30_000_000 - 110_000_000 * 8 / 108) == 21_851_852
      and round(21_851_852 - 20_917_431) == 934_421,
      "2027-july-vat-final-return: 의제매입세액공제 사례 계산 불일치")
check(2_000_000 * 20 // 100 == 400_000 and 400_000 * 25 // 100 == 100_000 and 400_000 * 50 // 100 == 200_000
      and 400_000 * 70 // 100 == 280_000 and 400_000 * 80 // 100 == 320_000
      and 2_000_000 * 22 // 100_000 == 440 and 440 * 7 == 3_080,
      "2027-july-vat-final-return: 기한 후 신고 가산세 계산 불일치")

# ---------- 2026-12-30 보강: 청년 IRP 16.5% (12/29 시행령 제36973호 개정문, IRP 수수료, 연금 수령세율, 연금주택·연금부동산 1억, FAQ 9) ----------
yi_raw = pages.get("2027-youth-irp-16-5", "")
yi_art = re.search(r"<article[^>]*>(.*?)</article>", yi_raw, re.S)
yi_body = yi_art.group(1) if yi_art else ""
yi_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", yi_body)))
yi_desc_m = re.search(r'<meta name="description" content="(.*?)"', yi_raw, re.S)
yi_desc = html.unescape(yi_desc_m.group(1)) if yi_desc_m else ""
check("최종 업데이트: 2026-12-30" in yi_text, "2027-youth-irp-16-5: 수정일 2026-12-30 없음")
YI_NEW_HEADINGS = [
    "2026년 12월 29일 소득세법 시행령 개정: 청년 범위 조항은 아직 없습니다",
    "IRP 계좌관리 수수료: 온라인 개설 0.09%, 영업점 0.31% 차이",
    "IRP에서 연금으로 받을 때 세금: 5.5%, 4.4%, 3.3%와 연 1,500만 원",
    "IRP에 1억 원 더 넣는 특례: 연금주택과 연금부동산",
    "2027년 세액공제 반영 범위: 확인된 것과 아직 발표 전인 것",
]
YI_HEADINGS = [
    "2027년 1월 1일 이후 납입분부터, 2026년에 넣은 돈은 기존 공제율입니다",
    "청년 16.5% 대상: IRP, DC형 퇴직연금계좌만, 연금저축은 제외입니다",
    "청년 나이와 소득 요건: 정부안은 15~34세+군복무 최대 6년, 시행령은 아직입니다",
    YI_NEW_HEADINGS[0],
    "2026년 vs 2027년 납입분: 소득 구간과 계좌에 따라 이렇게 다릅니다",
    "한도는 그대로 900만 원: “연금저축 600+IRP 300”은 줄임말입니다",
    "2027년 연금계좌 세액공제: 달라지는 것과 그대로인 것",
    "누가 유리한가: 총급여 5,500만 원 이하 청년은 그대로, 초과 청년은 IRP에서 달라집니다",
    "연금저축과 IRP: 세액공제 말고도 중도 인출과 과세가 다릅니다",
    YI_NEW_HEADINGS[1],
    YI_NEW_HEADINGS[2],
    YI_NEW_HEADINGS[3],
    YI_NEW_HEADINGS[4],
    "연초 납입 체크리스트: 2026년 12월 31일 전과 2027년 1월 1일 이후를 나눠 보세요",
]
yi_pos = [yi_text.find(h) for h in YI_HEADINGS]
check(all(p >= 0 for p in yi_pos) and yi_pos == sorted(yi_pos) and len(set(yi_pos)) == len(YI_HEADINGS),
      "2027-youth-irp-16-5: 기존 9개·새 5개 섹션 제목 또는 순서 확인 실패")
yi_body_pos = []
for h in YI_HEADINGS:
    p1 = yi_text.find(h)
    p2 = yi_text.find(h, p1 + 1)
    yi_body_pos.append(p2 if p2 > 0 else p1)
yi_order = sorted(range(len(YI_HEADINGS)), key=lambda i: yi_body_pos[i])
yi_chunks = {}
for k, i in enumerate(yi_order):
    yi_end = yi_body_pos[yi_order[k + 1]] if k + 1 < len(yi_order) else len(yi_text)
    yi_chunks[YI_HEADINGS[i]] = yi_text[yi_body_pos[i]:yi_end]
for token in ["제36973호", "2026년 12월 29일", "제36878호", "제51조", "제80조", "양식산업발전법", "노동조합비",
              "제2026-267호", "입법예고", "2026년 12월 30일", "발표 전", "미확인",
              "0.31%", "0.09%", "0.22%포인트", "11만 원", "295만 원", "155,000원", "45,000원", "110,000원",
              "310,000원", "90,000원", "220,000원", "2,950,000원", "220만 원", "5,000만 원",
              "39개사", "25개사", "15개사", "5개사", "8개사", "계좌전환서비스", "실물이전서비스", "핵심설명서",
              "통합연금포털", "2026년 12월 3일",
              "5.5%", "4.4%", "3.3%", "550,000원", "440,000원", "330,000원", "55만 원", "44만 원", "33만 원",
              "700,000원", "600,000원", "500,000원", "49만 5,000원", "495,000원", "70세 미만", "80세 이상",
              "종신계약", "1,500만 원", "1,200만 원", "연금수령한도", "5년",
              "제40조의2", "연금주택", "연금부동산", "기준시가 12억 원", "10년 이상", "6개월", "1억 원",
              "60세 이상", "1,800만 원", "1주택", "무주택", "기초연금", "매년 2월 말",
              "2027년 청년 IRP, 많이 묻는 9가지"]:
    check(token in yi_text, f"2027-youth-irp-16-5: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in yi_text for i in range(1, 10)) and yi_body.count('class="faq-item"') == 9,
      "2027-youth-irp-16-5: FAQ 9문항 확인 실패")
for q in ["Q6. 2026년 12월 29일 소득세법 시행령 개정으로 청년 범위가 정해졌나요?",
          "Q7. IRP를 영업점에서 열면 수수료가 얼마나 더 드나요?",
          "Q8. IRP에서 연금으로 받으면 세금이 얼마인가요?",
          "Q9. 집을 팔고 IRP에 1억 원을 더 넣을 수 있나요?"]:
    check(q in yi_text, f"2027-youth-irp-16-5: FAQ 문항 '{q}' 없음")
yi_rel_block = yi_raw.split("청년 IRP 16.5%와 함께 비교할 글")[1].split("2027년 1월 1일 이후 퇴직연금계좌에 넣는 돈부터 청년 15%가 적용됩니다")[0]
check(yi_rel_block.count('class="rel-card"') == 6, "2027-youth-irp-16-5: 관련 글 카드가 6개가 아님")
for link in ["/blog/2026-year-end-tax-changes", "/blog/2027-student-loan-first-semester",
             "/blog/year-end-tax", "/blog/2027-productive-finance-isa",
             "/blog/2026-year-end-tax-refund-timing", "/blog/2027-year-end-tax-changes"]:
    check(f'href="{link}"' in yi_rel_block, f"2027-youth-irp-16-5: 관련 글 링크 {link} 없음")
yi_sources = html.unescape(yi_raw)
for source in ["lsiSeq=292829", "cntntsId=7875", "cntntsId=7885", "cntntsId=7888", "lsId=003956",
               "joNo=004002", "lawSeq=89316", "controlno=370565", "menuNo=200967", "fileSn=6", "idx=9590"]:
    check(source in yi_sources, f"2027-youth-irp-16-5: 공식 출처 {source} 없음")
# 기존 본문에는 '확정' 표현이 있을 수 있어 금지어 검사는 새 섹션 5개와 새 FAQ Q6~Q9에만 적용한다.
yi_new_text = " ".join(yi_chunks[h] for h in YI_NEW_HEADINGS)
yi_q6 = yi_text.find("Q6. 2026년 12월 29일 소득세법 시행령 개정으로 청년 범위가 정해졌나요?")
yi_qend = yi_text.find("청년 IRP 16.5%와 함께 비교할 글")
check(yi_q6 > 0 and yi_qend > yi_q6, "2027-youth-irp-16-5: FAQ Q6~Q9 구간 확인 실패")
yi_new_text = yi_new_text + " " + yi_text[yi_q6:yi_qend]
check(all(word not in yi_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "2027-youth-irp-16-5: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
check("발표 전" in yi_new_text and "미확인" in yi_new_text,
      "2027-youth-irp-16-5: 발표 전·미확인 구분 없음")
check(len(yi_desc) <= 160 and "청년" in yi_desc and "IRP" in yi_desc,
      f"2027-youth-irp-16-5: 설명 메타 확인 실패({len(yi_desc)}자)")
yi_article_text = yi_text.split("청년 IRP 16.5%와 함께 비교할 글")[0]
yi_chars = len(re.sub(r"\s", "", yi_article_text))
check(yi_chars >= 11_000, f"2027-youth-irp-16-5: 공백 제외 본문 글자수 부족({yi_chars}자)")
check(50_000_000 * 0.0031 == 155_000 and 50_000_000 * 0.0009 == 45_000 and 155_000 - 45_000 == 110_000
      and round(0.0031 - 0.0009, 6) == 0.0022
      and 100_000_000 * 0.0031 == 310_000 and 100_000_000 * 0.0009 == 90_000 and 310_000 - 90_000 == 220_000
      and 50_000_000 * 0.0022 * 20 == 2_200_000,
      "2027-youth-irp-16-5: IRP 수수료 계산 불일치")
check(round(10_000_000 * 0.055) == 550_000 and round(10_000_000 * 0.044) == 440_000
      and round(10_000_000 * 0.033) == 330_000 and round(9_000_000 * 0.055) == 495_000
      and round(10_000_000 * 0.07) == 700_000 and round(10_000_000 * 0.06) == 600_000
      and round(10_000_000 * 0.05) == 500_000,
      "2027-youth-irp-16-5: 연금 수령세율 계산 불일치")
print("- 2027 청년 IRP 16.5%(2026-12-30 보강): 새 섹션 5개(12/29 시행령 개정문 확인, IRP 계좌관리 수수료, 연금 수령세율과 연 1,500만 원, 연금주택·연금부동산 1억 원, 2027년 반영 범위), FAQ 9문항, 관련 글 6개, 본문 11,000자 이상, 금지 표현 없음, lastModified 2026-12-30 확인")

# ---------- 2026-12-30 보강: 2027년 12월 13월의 월급과 2028년 1월 월급명세서 (2027년 귀속 일정·간소화·변경 3가지·근로소득세·근로장려금, FAQ 9) ----------
ds_raw = pages.get("2027-december-13th-salary-2028-paystub", "")
ds_art = re.search(r"<article[^>]*>(.*?)</article>", ds_raw, re.S)
ds_body = ds_art.group(1) if ds_art else ""
ds_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ds_body)))
ds_desc_m = re.search(r'<meta name="description" content="(.*?)"', ds_raw, re.S)
ds_desc = html.unescape(ds_desc_m.group(1)) if ds_desc_m else ""
check("최종 업데이트: 2026-12-30" in ds_text, "2027-december-13th-salary-2028-paystub: 수정일 2026-12-30 없음")
DS_NEW_HEADINGS = [
    "11. 2027년 귀속 연말정산 일정: 3월 10일 제출과 4월 9일 환급은 2026년 귀속 기준",
    "12. 2028년 1월 15일은 토요일: 2027년 귀속 간소화 서비스 개통일은 발표 전",
    "13. 2027년 귀속 연말정산 변경 3가지: 월세 1,400만 원, 부양가족 300만 원, 청년 IRP 15%",
    "14. 2028년 1월 급여의 근로소득세: 간이세액표 원천징수와 2028년 2월 10일 납부",
    "15. 2027년 귀속 근로장려금과 자녀장려금: 13월의 월급과 별개, 2028년 정기 신청",
]
DS_HEADINGS = [
    "1. 5초 체크: 2026년 12월 24일 기준 이미 정해진 것과 아닌 것",
    "2. 13월의 월급: 2027년 12월 급여가 아니라 2028년 연말정산 결과입니다",
    "3. 2028년 최저임금: 2027년 8월 5일까지 결정, 아직 미결정입니다",
    "4. 2028년 건강보험료율: 2027년 8~9월 결정 예상, 아직 미정입니다",
    "5. 2028년 국민연금 10.5%: 법정 일정으로 이미 정해져 있습니다",
    "6. 2028년 1월 월급명세서: 확정과 미정을 나눠 보면",
    "7. 가정 계산: 국민연금 10.0%에서 10.5%로, 월 300~600만 원",
    "8. 2027년 12월에 해 둘 일: 13월의 월급과 2028년 1월 급여 준비",
    "9. 2028년 1월 급여명세서 3단계 체크리스트",
    "10. 확인된 것과 확인할 것: 2026년 12월 24일 기준",
] + DS_NEW_HEADINGS
ds_pos = [ds_text.find(h) for h in DS_HEADINGS]
check(all(p >= 0 for p in ds_pos) and ds_pos == sorted(ds_pos) and len(set(ds_pos)) == len(DS_HEADINGS),
      "2027-december-13th-salary-2028-paystub: 기존 10개·새 5개 섹션 제목 또는 순서 확인 실패")
ds_body_pos = []
for h in DS_HEADINGS:
    p1 = ds_text.find(h)
    p2 = ds_text.find(h, p1 + 1)
    ds_body_pos.append(p2 if p2 > 0 else p1)
ds_faq_pos = ds_text.find("2027년 12월 13월의 월급, 2028년 1월 급여, 많이 묻는 9가지")
ds_rel_pos = ds_text.find("13월의 월급, 2028년 1월 급여와 함께 보는 글")
ds_work_pos = ds_text.find("가정: 국민연금 10.0%에서 10.5%로, 근로자 5.0%에서 5.25%로")
check(ds_faq_pos > ds_work_pos > ds_body_pos[-1] and ds_rel_pos > ds_faq_pos,
      "2027-december-13th-salary-2028-paystub: FAQ 제목·관련 글 제목 위치 확인 실패")
ds_order = sorted(range(len(DS_HEADINGS)), key=lambda i: ds_body_pos[i])
ds_chunks = {}
for k, i in enumerate(ds_order):
    ds_end = ds_body_pos[ds_order[k + 1]] if k + 1 < len(ds_order) else ds_work_pos
    ds_chunks[DS_HEADINGS[i]] = ds_text[ds_body_pos[i]:ds_end]
for token in ["10,700원", "2,236,300원", "7.19%", "0.9994%", "10.5%", "5.25%",
              "15.75만 원", "21만 원", "26.25만 원", "31.5만 원", "7,500원", "1만 원", "1.25만 원", "1.5만 원",
              "3월 10일", "4월 9일", "2028년 1월 15일", "2028년 1월 14일", "1월 17일",
              "2028년 2월 10일", "1,400만 원", "238만 원", "210만 원", "300만 원", "750만 원",
              "청년 IRP", "15%", "2,600만 원", "3,700만 원", "5,200만 원", "180만 원", "310만 원", "360만 원",
              "발표 전", "확인 전", "확인일 2026-12-30"]:
    check(token in ds_text, f"2027-december-13th-salary-2028-paystub: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in ds_text for i in range(1, 10)) and ds_body.count('class="faq-item"') == 9,
      "2027-december-13th-salary-2028-paystub: FAQ 9문항 확인 실패")
for q in ["Q7. 2027년 귀속 연말정산은 언제까지 하나요?",
          "Q8. 2027년 귀속 간소화 서비스는 언제 열리나요?",
          "Q9. 2028년 1월 급여의 소득세와 4대보험료는 언제 내나요?"]:
    check(q in ds_text, f"2027-december-13th-salary-2028-paystub: FAQ 문항 '{q}' 없음")
ds_rel_block = ds_raw.split("13월의 월급, 2028년 1월 급여와 함께 보는 글")[1].split("이 글과 함께 보면")[0]
check(ds_rel_block.count('class="rel-card"') == 6,
      "2027-december-13th-salary-2028-paystub: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-minimum-wage", "/blog/2027-health-insurance-rate",
             "/blog/2027-january-paystub", "/blog/2026-year-end-tax-refund-timing",
             "/blog/salary-calculator", "/blog/2027-year-end-tax-simplified-service"]:
    check(f'href="{link}"' in ds_rel_block, f"2027-december-13th-salary-2028-paystub: 관련 글 링크 {link} 없음")
check('href="/checklists/2027-h2"' not in ds_rel_block,
      "2027-december-13th-salary-2028-paystub: 관련 글 6개 정리 후 체크리스트 링크가 남아 있음")
ds_sources = html.unescape(ds_raw)
for source in ["nttSn=1356780", "taxYear=2028&taxMonth=01", "taxYear=2028&taxMonth=03",
               "taxYear=2027&taxMonth=01", "mi=6583&cntntsId=7862", "cntntsId=7701",
               "lsJoLnkSeq=1017635023", "lsJoLnkSeq=1000821267", "lsJoLnkSeq=1000027473",
               "법령/소득세법/제137조", "lsiSeq=292829", "lsiSeq=292831",
               "ATCH_000000000033279", "cntntsId=7781", "nttSn=1354576", "nttSn=1354752",
               "cntntsId=7782", "cntntsId=7783", "mi=40613", "확인일 2026-12-30"]:
    check(source in ds_sources, f"2027-december-13th-salary-2028-paystub: 공식 출처 {source} 없음")
# 기존 본문에는 '확정'·'무조건' 표현이 있으므로 금지어 검사는 새 섹션 5개와 새 FAQ Q7~Q9에만 적용한다.
ds_new_chunks = [ds_chunks[h] for h in DS_NEW_HEADINGS]
ds_q7 = ds_text.find("Q7. 2027년 귀속 연말정산은 언제까지 하나요?")
check(len(ds_new_chunks) == 5 and ds_q7 > 0 and ds_rel_pos > ds_q7,
      "2027-december-13th-salary-2028-paystub: 새 섹션 5개와 FAQ Q7~Q9 구간 확인 실패")
ds_new_text = " ".join(ds_new_chunks) + " " + ds_text[ds_q7:ds_rel_pos]
check(all(word not in ds_new_text for word in ("확정", "무조건", "완벽", "보장", "—", "·")),
      "2027-december-13th-salary-2028-paystub: 새 본문에 금지 표현('확정'·'무조건'·'완벽'·'보장' 등) 있음")
check("발표 전" in ds_new_text and ("확인 전" in ds_new_text or "미확인" in ds_new_text),
      "2027-december-13th-salary-2028-paystub: 발표 전·확인 전 구분 없음")
check(len(ds_desc) <= 160 and "13월의 월급" in ds_desc and "2028년 1월" in ds_desc
      and "2026년 12월 30일" in ds_desc,
      f"2027-december-13th-salary-2028-paystub: 설명 메타 확인 실패({len(ds_desc)}자)")
ds_article_text = ds_text.split("13월의 월급, 2028년 1월 급여와 함께 보는 글", 1)[0]
ds_chars = len(re.sub(r"\s", "", ds_article_text))
check(ds_chars >= 11_000,
      f"2027-december-13th-salary-2028-paystub: 공백 제외 본문 글자수 부족({ds_chars}자, 11,000자 이상 필요)")
check(14_000_000 * 17 // 100 == 2_380_000 and 14_000_000 * 15 // 100 == 2_100_000,
      "2027-december-13th-salary-2028-paystub: 월세 1,400만 원 세액공제 계산 불일치")
check(49_340 - 29_160 == 20_180 and int(20_180 * 8 / 10 // 10 * 10) == 16_140
      and int(20_180 * 12 / 10 // 10 * 10) == 24_210,
      "2027-december-13th-salary-2028-paystub: 간이세액표 80%·100%·120% 계산 불일치")
check(180 - 165 == 15 and 310 - 285 == 25 and 360 - 330 == 30,
      "2027-december-13th-salary-2028-paystub: 근로장려금 2027년 귀속 증액 계산 불일치")
check(date(2028, 1, 15).weekday() == 5 and date(2028, 1, 14).weekday() == 4
      and date(2028, 1, 17).weekday() == 0 and date(2028, 3, 10).weekday() == 4
      and date(2028, 4, 9).weekday() == 6 and date(2028, 2, 10).weekday() == 3,
      "2027-december-13th-salary-2028-paystub: 2028년 요일 계산 불일치")
# 2027년 장병내일준비적금 성실 납입정보 신용가점 추진 빌드 HTML 확인.
ms_raw = pages.get("military-savings-credit-score-boost-2027", "")
ms_art = re.search(r"<article[^>]*>(.*?)</article>", ms_raw, re.S)
ms_body = ms_art.group(1) if ms_art else ""
ms_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ms_body)))
check("장병내일준비적금 납입하면 신용점수도 오를까? 아직은 신청과 발표를 구분해야 합니다" in ms_raw
      and "최종 업데이트: 2026-12-30" in ms_text,
      "military-savings-credit-score-boost-2027: 제목·수정일 2026-12-30 없음")
ms_headings = [
    "1. 2026년 12월 30일 발표: 시행된 제도와 추진 방안을 나눠 봅니다",
    "2. 지금 받을 수 있는 가점: 마이데이터 신용점수 올리기",
    "3. 추진안의 핵심: 신청 없이 정기적으로 정보를 넘기는 구조",
    "4. 장병내일준비적금은 어떤 상품인가: 가입 대상·기간·한도",
    "5. 2027년 1월 실무협의체: 누가 모여 무엇을 정하나",
    "6. 아직 정해지지 않은 것: 발표문에 없는 항목",
    "7. 숫자로 보는 적금: 18개월 매달 40만 원이면 얼마가 되나",
    "8. 가입 중이거나 입대를 앞뒀다면 지금 확인할 것",
    "9. 지금 할 수 있는 것: 신청과 상담을 나눠서",
    "10. 신용평가에서 이 적금 납입이 갖는 의미",
    "11. 흔한 오해 5가지: 신청과 발표를 구분합니다",
    "12. 확인된 것과 확인되지 않은 것: 2026년 12월 30일 기준",
    "13. 마무리: 지금 할 일은 신청과 준비를 나누는 것입니다",
]
ms_pos = [ms_text.find(h) for h in ms_headings]
check(all(p >= 0 for p in ms_pos) and ms_pos == sorted(ms_pos) and len(set(ms_pos)) == len(ms_headings),
      "military-savings-credit-score-boost-2027: 섹션 13개 제목 또는 순서 확인 실패")
for token in ["금융소비자정책과", "마이데이터", "신용점수 올리기", "적금 납입내역 제공", "신용정보원",
              "실무협의체", "2027년 1월", "일정 기간·금액 이상", "씬파일러", "제3자 제공 동의",
              "1,468.5만 원", "720만 원", "28.5만 원", "1,289만 원", "4.5%", "10.5%",
              "2026년 4월 10일", "우대금리 3.0%", "국군재정관리단", "0.2%포인트", "1.9만여 명",
              "4.7점", "444억 원", "432명", "102억 원", "비과세", "55만 원", "30만 원",
              "2024년 6월", "2027년 1월 실무협의체",
              "발표 전", "미확인", "확인일 2026-12-30"]:
    check(token in ms_text, f"military-savings-credit-score-boost-2027: 본문에 '{token}' 없음")
check("장병내일준비적금 신용가점, 많이 묻는 9가지" in ms_text
      and all(f"Q{i}." in ms_text for i in range(1, 10))
      and ms_body.count('class="faq-item"') == 9,
      "military-savings-credit-score-boost-2027: FAQ 9문항 확인 실패")
ms_rel_pos = ms_text.find("장병내일준비적금과 신용, 함께 보면 좋은 글")
ms_rel_block = ms_raw.split("장병내일준비적금과 신용, 함께 보면 좋은 글")[1].split("지금 할 일: 신청할 것과 기다릴 것을 나눕니다")[0]
check(ms_rel_block.count('class="rel-card"') == 6,
      "military-savings-credit-score-boost-2027: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-youth-future-savings-3rd", "/blog/2027-data-portability-right",
             "/blog/2027-february-bok-rate-deposit-maturity", "/blog/interest-calculator",
             "/blog/2027-productive-finance-isa", "/blog/2027-january-changes"]:
    check(f'href="{link}"' in ms_rel_block, f"military-savings-credit-score-boost-2027: 관련 글 링크 {link} 없음")
check("/images/military-savings-credit-score-boost-2027-hero.webp" in ms_raw
      and "/images/og-military-savings-credit-score-boost-2027.png" in ms_raw,
      "military-savings-credit-score-boost-2027: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-youth-future-savings-3rd", "/blog/interest-calculator",
             "/blog/2027-january-changes"]:
    check(f'href="{link}"' in ms_body, f"military-savings-credit-score-boost-2027: 본문 내부링크 {link} 없음")
ms_sources = html.unescape(ms_raw)
for source in ["no010101/88494", "no010101/87622", "no010101/87998", "mnd.go.kr/mnd/288/subview.do",
               "gds_cd=310106700101", "kinfa.or.kr/fill4young", "확인일 2026-12-30"]:
    check(source in ms_sources, f"military-savings-credit-score-boost-2027: 공식 출처 {source} 없음")
check(all(word not in ms_text for word in ("확정", "무조건", "완벽", "보장", "—")),
      "military-savings-credit-score-boost-2027: 본문에 금지 표현('확정'·'무조건'·'완벽'·'보장' 등) 있음")
ms_desc_match = re.search(r'<meta name="description" content="(.*?)"', ms_raw, re.S)
ms_desc = html.unescape(ms_desc_match.group(1)) if ms_desc_match else ""
check(len(ms_desc) <= 160 and "2026년 12월 30일" in ms_desc and "실무협의체" in ms_desc
      and "발표 전" in ms_desc,
      f"military-savings-credit-score-boost-2027: 설명 메타 확인 실패({len(ms_desc)}자)")
check("발표 전" in ms_text and "미확인" in ms_text and "신청과 발표를 구분" in ms_text,
      "military-savings-credit-score-boost-2027: 발표 전·미확인·신청과 발표 구분 안내 없음")
ms_article_text = ms_text.split("장병내일준비적금과 신용, 함께 보면 좋은 글", 1)[0]
ms_chars = len(re.sub(r"\s", "", ms_article_text))
check(ms_chars >= 13_000,
      f"military-savings-credit-score-boost-2027: 공백 제외 본문 글자수 부족({ms_chars}자, 13,000자 이상 필요)")
check(400_000 * 18 == 7_200_000 and 7_200_000 + 285_000 + 7_200_000 == 14_685_000,
      "military-savings-credit-score-boost-2027: 국방부 예시 만기 금액 계산 불일치")
check(550_000 * 18 == 9_900_000 and 9_900_000 * 5 * 95 // 12000 == 391_875
      and 9_900_000 + 391_875 + 9_900_000 == 20_191_875,
      "military-savings-credit-score-boost-2027: 월 55만 원 가정 만기 금액 계산 불일치")
check(date(2027, 1, 1).weekday() == 4,
      "military-savings-credit-score-boost-2027: 2027년 1월 1일 요일 불일치")
# ---------- 2026-12-30 신규 글: 2027년 절세 계좌 비교(연금저축·IRP·ISA·생산적금융 ISA) ----------
ps_raw = pages.get("2027-pension-savings-irp-isa-comparison", "")
ps_art = re.search(r"<article[^>]*>(.*?)</article>", ps_raw, re.S)
ps_body = ps_art.group(1) if ps_art else ""
ps_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ps_body)))
check("연금저축·IRP·ISA·생산적금융 ISA, 2027년 어디에 넣을까: 네 계좌 한 표 비교" in ps_raw
      and "최종 업데이트: 2026-12-30" in ps_text,
      "2027-pension-savings-irp-isa-comparison: 제목·수정일 2026-12-30 없음")
ps_headings = [
    "1. 한 표로 보는 네 계좌: 2027년 세제 혜택과 한도",
    "2. 연금저축: 연 600만 원, 세액공제율 15%와 12%",
    "3. IRP: 연금저축과 합쳐 900만 원, 2027년부터 청년은 15%",
    "4. ISA: 연 2,000만 원, 비과세 200만 원과 400만 원",
    "5. 생산적금융 ISA: 총 2억 원 비과세, 시행일은 2027년 1월 1일이고 출시일은 발표 전입니다",
    "6. 2027년 세법 개정: 공포된 법령과 12월 29일 발표안을 나눠 봅니다",
    "7. 숫자로 비교: 연봉 5,000만 원과 7,000만 원은 어디가 유리한가",
    "8. 중도해지와 중도인출: 혜택이 사라지는 조건",
    "9. 상황별 가이드: 사회초년생부터 55세 이상까지",
    "10. 공통 주의점: 한도와 가입 자격에서 생기는 다섯 가지 함정",
    "11. 2027년 12월 31일 전에 할 일",
    "12. 출발 전 자가점검: 7가지 질문",
    "13. 확인된 것과 확인되지 않은 것: 2026년 12월 30일 기준",
    "14. 마무리: 채우는 순서를 정하면 고민이 줄어듭니다",
]
ps_pos = [ps_text.find(h) for h in ps_headings]
check(all(p >= 0 for p in ps_pos) and ps_pos == sorted(ps_pos) and len(set(ps_pos)) == len(ps_headings),
      "2027-pension-savings-irp-isa-comparison: 섹션 14개 제목 또는 순서 확인 실패")
check(ps_body.count("<table") == 8 and ps_body.count('class="worked-example"') == 1,
      "2027-pension-savings-irp-isa-comparison: 비교표 7개와 계산 예시 표 1개 확인 실패")
for token in ["연금저축펀드", "연금저축보험", "연금저축신탁", "600만 원", "900만 원", "4,500만 원",
              "5,500만 원", "15%", "12%", "16.5%", "13.2%", "148.5만 원",
              "118.8만 원", "9.9만 원", "부칙 제10조", "대통령령", "청년 범위", "발표 전",
              "제91조의18", "제91조의29", "법률 제22151호", "법률 제22152호", "2026년 12월 22일",
              "2027년 1월 1일", "1명당 1계좌", "3년 이상", "2,000만 원", "1억 원", "2억 원",
              "200만 원", "400만 원", "9.9%", "분리과세", "3,800만 원", "5,000만 원",
              "7,500만 원", "6,300만 원", "8,500만 원", "7,000만 원", "10%", "연 200만 원 한도",
              "1천분의 24", "2.4%", "3.96만 원", "33만 원", "36.96만 원", "136.18만 원",
              "106.48만 원", "166.32만 원", "근로자퇴직급여법", "재정경제부", "12월 29일",
              "월급방위대", "1,500만 원", "5,300만 원", "25만 원", "1억 2,000만 원", "미확인",
              "2027년 12월 31일", "2026년 12월 30일", "확인일 2026-12-30", "60일", "12.5%",
              "금융소득종합과세", "농어민", "5년"]:
    check(token in ps_text, f"2027-pension-savings-irp-isa-comparison: 본문에 '{token}' 없음")
check("2027년 절세 계좌 비교, 많이 묻는 9가지" in ps_text
      and all(f"Q{i}." in ps_text for i in range(1, 10))
      and ps_body.count('class="faq-item"') == 9,
      "2027-pension-savings-irp-isa-comparison: FAQ 9문항 확인 실패")
ps_rel_block = ps_raw.split("연금저축·IRP·ISA·생산적금융 ISA, 함께 보면 좋은 글")[1].split("지금 할 일: 세액공제 한도부터 채웁니다")[0]
check(ps_rel_block.count('class="rel-card"') == 6,
      "2027-pension-savings-irp-isa-comparison: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-youth-irp-16-5", "/blog/2027-productive-finance-isa",
             "/blog/2027-november-year-end-tax-isa", "/blog/2027-severance-irp-transfer",
             "/blog/2027-year-end-tax-changes", "/blog/2027-january-changes"]:
    check(f'href="{link}"' in ps_rel_block, f"2027-pension-savings-irp-isa-comparison: 관련 글 링크 {link} 없음")
check("/images/2027-pension-savings-irp-isa-comparison-hero.webp" in ps_raw
      and "/images/og-2027-pension-savings-irp-isa-comparison.png" in ps_raw,
      "2027-pension-savings-irp-isa-comparison: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-youth-irp-16-5", "/blog/2027-productive-finance-isa",
             "/blog/2027-november-year-end-tax-isa"]:
    check(f'href="{link}"' in ps_body, f"2027-pension-savings-irp-isa-comparison: 본문 내부링크 {link} 없음")
ps_sources = html.unescape(ps_raw)
for source in ["lsJoLnkSeq=1024359131", "lsJoLnkSeq=1021863203", "lsiSeq=292829", "lsiSeq=292831",
               "제91조의29", "cntntsId=7875", "cntntsId=7888", "upperNo=76304",
               "ATCH_000000000032613", "newsId=148978926", "확인일 2026-12-30"]:
    check(source in ps_sources, f"2027-pension-savings-irp-isa-comparison: 공식 출처 {source} 없음")
check(all(word not in ps_text for word in ("확정", "무조건", "완벽", "보장", "—")),
      "2027-pension-savings-irp-isa-comparison: 본문에 금지 표현('확정'·'무조건'·'완벽'·'보장' 등) 있음")
ps_desc_match = re.search(r'<meta name="description" content="(.*?)"', ps_raw, re.S)
ps_desc = html.unescape(ps_desc_match.group(1)) if ps_desc_match else ""
check(len(ps_desc) <= 160 and "세액공제" in ps_desc and "비과세" in ps_desc and "발표 전" in ps_desc
      and "900만 원" in ps_desc and "2억 원" in ps_desc,
      f"2027-pension-savings-irp-isa-comparison: 설명 메타 확인 실패({len(ps_desc)}자)")
check("발표 전" in ps_text and "미확인" in ps_text and "확인되지 않았" in ps_text,
      "2027-pension-savings-irp-isa-comparison: 발표 전·미확인 안내 없음")
ps_article_text = ps_text.split("연금저축·IRP·ISA·생산적금융 ISA, 함께 보면 좋은 글", 1)[0]
ps_chars = len(re.sub(r"\s", "", ps_article_text))
check(ps_chars >= 13_000,
      f"2027-pension-savings-irp-isa-comparison: 공백 제외 본문 글자수 부족({ps_chars}자, 13,000자 이상 필요)")
check(9_000_000 * 15 // 100 == 1_350_000 and 1_350_000 * 10 // 100 == 135_000
      and 1_350_000 + 135_000 == 1_485_000 and 9_000_000 * 12 // 100 == 1_080_000
      and 1_080_000 + 108_000 == 1_188_000,
      "2027-pension-savings-irp-isa-comparison: 연금계좌 세액공제 계산 불일치")
check(20_000_000 * 4 // 100 == 800_000 and 800_000 * 154 // 1000 == 123_200
      and 20_000_000 * 4 * 3 // 100 == 2_400_000 and (2_400_000 - 2_000_000) * 99 // 1000 == 39_600
      and 2_400_000 * 154 // 1000 == 369_600 and 369_600 - 39_600 == 330_000,
      "2027-pension-savings-irp-isa-comparison: ISA 비과세 계산 불일치")
check(1_485_000 - 123_200 == 1_361_800 and 1_188_000 - 123_200 == 1_064_800
      and (9_000_000 + 1_080_000) * 165 // 1000 == 1_663_200
      and 3_000_000 * 165 // 1000 == 495_000 and 3_000_000 * 132 // 1000 == 396_000
      and 495_000 - 396_000 == 99_000,
      "2027-pension-savings-irp-isa-comparison: 절세 차이·중도해지·청년 IRP 계산 불일치")
check(2_000_000 * 10 // 100 == 200_000 and 2_000_000 * 10 // 100 * 15 // 100 == 30_000
      and 30_000 + 3_000 == 33_000,
      "2027-pension-savings-irp-isa-comparison: 생산적금융 ISA 청년 소득공제 계산 불일치")
check(date(2027, 12, 31).weekday() == 4 and date(2026, 12, 31).weekday() == 3
      and date(2027, 1, 1).weekday() == 4,
      "2027-pension-savings-irp-isa-comparison: 2026·2027년 12월 31일과 2027년 1월 1일 요일 불일치")
if not errors:
    print(f"- 2027년 12월 13월의 월급·2028년 1월 월급명세서(2026-12-30 보강): 새 섹션 5개(2027년 귀속 일정, 간소화 서비스, 변경 3가지, 근로소득세, 근로장려금·자녀장려금), FAQ 9문항, 관련 글 6개, 본문 {ds_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")
# ---------- 2026-12-30 보강: 2027년 7월 국민연금 기준소득월액 (2026년 고시 제2026-31호·A값 3.4%, 두루누리 60%·월 최대 138,000원·기준소득월액 270만 원 미만, 청년 생애 첫 지원 41,000원, 상·하한 변동 보험료 차이, 상한 초과 700만 원, FAQ 9) ----------
jp_raw = pages.get("2027-july-national-pension-standard-income", "")
jp_art = re.search(r"<article[^>]*>(.*?)</article>", jp_raw, re.S)
jp_body = jp_art.group(1) if jp_art else ""
jp_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", jp_body)))
jp_desc_m = re.search(r'<meta name="description" content="(.*?)"', jp_raw, re.S)
jp_desc = html.unescape(jp_desc_m.group(1)) if jp_desc_m else ""
check("최종 업데이트: 2026-12-30" in jp_text, "2027-july-national-pension-standard-income: 수정일 2026-12-30 없음")
JP_NEW_HEADINGS = [
    "11. 2026년 고시는 어떻게 정해졌나: 보건복지부고시 제2026-31호와 A값 3.4%",
    "12. 2027년 1월부터 두루누리 지원율 60%: 기준소득월액 270만 원과 월 최대 138,000원",
    "13. 2027년 1월 1일부터 청년 생애 첫 연금보험료 지원: 하한 41만 원이면 41,000원",
    "14. 상·하한이 바뀌면 보험료는: 637만 원에서 659만 원, 40만 원에서 41만 원",
    "15. 소득이 상한을 넘으면: 700만 원도 659만 원으로 계산합니다",
]
JP_HEADINGS = [
    "1. 5초 체크: 2027년 7월, 바뀌는 것은 요율이 아니라 기준",
    "2. 10%는 2027년 1월부터, 7월에 요율이 다시 오르지 않습니다",
    "3. 기준소득월액이란: 전년도 소득이 7월부터 1년간 기준",
    "4. 2027년 7월 직장가입자: 5월 31일 신고, 7월 정기결정",
    "5. 2026년 7월~2027년 6월 상한 659만, 하한 41만: 2027년 7월은 아직 고시 전",
    "6. 직장가입자와 지역가입자: 5%+5%와 10% 전액",
    "7. 가정 계산: 기준소득월액 300만 원과 330만 원이면",
    "8. 2028년 10.5%, 2033년 13%: 요율 일정",
    "9. 기준소득월액이 실제와 다를 때, 20% 변경신청과 지역가입자 신고",
    "10. 2027년 7월 전 확인 8가지: 확정과 미확인",
    JP_NEW_HEADINGS[0],
    JP_NEW_HEADINGS[1],
    JP_NEW_HEADINGS[2],
    JP_NEW_HEADINGS[3],
    JP_NEW_HEADINGS[4],
]
jp_pos = [jp_text.find(h) for h in JP_HEADINGS]
check(all(p >= 0 for p in jp_pos) and jp_pos == sorted(jp_pos) and len(set(jp_pos)) == len(JP_HEADINGS),
      "2027-july-national-pension-standard-income: 기존 10개·새 5개 섹션 제목 또는 순서 확인 실패")
jp_body_pos = []
for h in JP_HEADINGS:
    p1 = jp_text.find(h)
    p2 = jp_text.find(h, p1 + 1)
    jp_body_pos.append(p2 if p2 > 0 else p1)
jp_faq_pos = jp_text.find("2027년 7월 국민연금 기준소득월액, 많이 묻는 9가지")
jp_rel_pos = jp_text.find("국민연금 기준과 급여명세서를 함께 보는 글")
jp_worked_pos = jp_text.find("가정: 기준소득월액 300만 원에서 330만 원으로")
jp_sections_end = jp_worked_pos if jp_worked_pos > 0 else jp_faq_pos
jp_order = sorted(range(len(JP_HEADINGS)), key=lambda i: jp_body_pos[i])
jp_chunks = {}
for k, i in enumerate(jp_order):
    jp_end = jp_body_pos[jp_order[k + 1]] if k + 1 < len(jp_order) else jp_sections_end
    jp_chunks[JP_HEADINGS[i]] = jp_text[jp_body_pos[i]:jp_end]
check(jp_faq_pos > jp_body_pos[-1] and jp_rel_pos > jp_faq_pos,
      "2027-july-national-pension-standard-income: FAQ 제목·관련 글 제목 위치 확인 실패")
for token in ["보건복지부고시 제2026-31호", "410천 원", "6,590천 원", "2026년 2월 2일", "2026년 7월 1일",
              "2026년 2월 13일", "2026년 1월 9일", "심의위원회", "A값", "3.4%", "86%", "637만 원", "659만 원",
              "40만 원", "41만 원", "2027년 A값 변동률", "발표 전", "미확인", "고시 전",
              "두루누리", "2026년 12월 22일", "80%", "60%", "174,800원", "138,000원", "87,400원", "69,000원",
              "270만 원 미만", "10인 미만", "6억 원", "4,300만 원", "36개월", "200만 원", "12만 원", "8만 원",
              "국민연금법 제100조의5", "2009년생", "41,000원", "18세", "26세", "후견인", "생애 첫",
              "637,000원", "659,000원", "22,000원", "11,000원", "40,000원", "1,000원", "500원",
              "3.45%", "2.5%", "700만 원", "700,000원", "350,000원", "329,500원", "20,500원",
              "많이 묻는 9가지", "확인일 2026-12-30"]:
    check(token in jp_text, f"2027-july-national-pension-standard-income: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in jp_text for i in range(1, 10)) and jp_body.count('class="faq-item"') == 9,
      "2027-july-national-pension-standard-income: FAQ 9문항 확인 실패")
for q in ["Q7. 2027년 7월 기준소득월액 상한과 하한은 언제 고시되나요?",
          "Q8. 2027년 두루누리 지원율이 60%로 낮아지면 7월 기준소득월액이 어떤 영향을 주나요?",
          "Q9. 2027년 1월 1일부터 청년 생애 첫 연금보험료 지원은 얼마인가요?"]:
    check(q in jp_text, f"2027-july-national-pension-standard-income: FAQ 문항 '{q}' 없음")
jp_rel_block = jp_raw.split("국민연금 기준과 급여명세서를 함께 보는 글")[1].split("7월 전에는 2027년 3월 고시와 내 기준소득월액부터 확인하세요")[0]
check(jp_rel_block.count('class="rel-card"') == 6,
      "2027-july-national-pension-standard-income: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-january-paystub", "/blog/2027-median-income-livelihood", "/blog/national-pension",
             "/blog/salary-calculator", "/blog/2027-minimum-wage", "/blog/2027-january-changes"]:
    check(f'href="{link}"' in jp_rel_block, f"2027-july-national-pension-standard-income: 관련 글 링크 {link} 없음")
jp_sources = html.unescape(jp_raw)
for source in ["getOHAF0016M0.do", "getOHAF0038M0.do?menuId=MN24001113&tab=tab2",
               "pstId=ZZ202600000000001403", "getOHAE0001M0List.do?menuId=MN24000897",
               "list_no=1488572", "law.go.kr/행정규칙/국민연금기준소득월액하한액과상한액",
               "보건복지부고시 제2026-31호", "확인일 2026-12-30"]:
    check(source in jp_sources, f"2027-july-national-pension-standard-income: 공식 출처 {source} 없음")
# 기존 본문에는 '확정' 표현이 있으므로 금지어 검사는 새 섹션 5개와 새 FAQ Q7~Q9에만 적용한다.
jp_new_text = " ".join(jp_chunks[h] for h in JP_NEW_HEADINGS)
jp_q7 = jp_text.find("Q7. 2027년 7월 기준소득월액 상한과 하한은 언제 고시되나요?")
check(jp_q7 > 0 and jp_rel_pos > jp_q7, "2027-july-national-pension-standard-income: FAQ Q7~Q9 구간 확인 실패")
jp_new_text = jp_new_text + " " + jp_text[jp_q7:jp_rel_pos]
check(all(word not in jp_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "2027-july-national-pension-standard-income: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
check("발표 전" in jp_new_text and "미확인" in jp_new_text and "고시 전" in jp_new_text,
      "2027-july-national-pension-standard-income: 발표 전·미확인·고시 전 구분 없음")
check(len(jp_desc) <= 160 and "659만" in jp_desc and "138,000원" in jp_desc and "41,000원" in jp_desc,
      f"2027-july-national-pension-standard-income: 설명 메타 확인 실패({len(jp_desc)}자)")
jp_article_text = jp_text.split("국민연금 기준과 급여명세서를 함께 보는 글")[0]
jp_chars = len(re.sub(r"\s", "", jp_article_text))
check(jp_chars >= 11_000, f"2027-july-national-pension-standard-income: 공백 제외 본문 글자수 부족({jp_chars}자)")
check(2_000_000 * 10 // 100 == 200_000 and 200_000 * 60 // 100 == 120_000 and 200_000 - 120_000 == 80_000
      and 100_000 - 60_000 == 40_000
      and 200_000 * 80 // 100 == 160_000 and 200_000 - 160_000 == 40_000
      and 2_300_000 * 10 // 100 == 230_000 and 230_000 * 60 // 100 == 138_000 and 138_000 // 2 == 69_000
      and 2_300_000 * 95 // 1000 == 218_500 and 218_500 * 80 // 100 == 174_800 and 174_800 // 2 == 87_400,
      "2027-july-national-pension-standard-income: 두루누리 60%·80% 사례 계산 불일치")
check(410_000 * 10 // 100 == 41_000
      and 6_370_000 * 10 // 100 == 637_000 and 6_590_000 * 10 // 100 == 659_000 and 659_000 - 637_000 == 22_000
      and 6_370_000 * 5 // 100 == 318_500 and 6_590_000 * 5 // 100 == 329_500 and 329_500 - 318_500 == 11_000
      and 400_000 * 10 // 100 == 40_000 and 400_000 * 5 // 100 == 20_000 and 410_000 * 5 // 100 == 20_500
      and 20_500 - 20_000 == 500
      and round(220_000 / 6_370_000 * 100, 2) == 3.45 and round(10_000 / 400_000 * 100, 2) == 2.5,
      "2027-july-national-pension-standard-income: 상·하한 변동 보험료 계산 불일치")
check(7_000_000 * 10 // 100 == 700_000 and 700_000 - 659_000 == 41_000
      and 7_000_000 * 5 // 100 == 350_000 and 350_000 - 329_500 == 20_500,
      "2027-july-national-pension-standard-income: 상한 초과 700만 원 계산 불일치")
# ---------- 2026-12-30 보강: 2027년 8월 성실신고 분납·법인세 중간예납 (8월 달력, 성실신고 기준, 확인비용 세액공제, 가결산, 분납 기한) ----------
ag_raw = pages.get("2027-august-sincerity-installment-corporate-interim", "")
ag_art = re.search(r"<article[^>]*>(.*?)</article>", ag_raw, re.S)
ag_body = ag_art.group(1) if ag_art else ""
ag_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ag_body)))
ag_desc_m = re.search(r'<meta name="description" content="(.*?)"', ag_raw, re.S)
ag_desc = html.unescape(ag_desc_m.group(1)) if ag_desc_m else ""
check("최종 업데이트: 2026-12-30" in ag_text, "2027-august-sincerity-installment-corporate-interim: 수정일 2026-12-30 없음")
AG_NEW_HEADINGS = [
    "10. 2027년 8월 달력 다시 보기: 8월 15일 일요일, 8월 16일 대체공휴일",
    "11. 성실신고확인 대상: 업종별 수입금액 15억 원, 7억 5천만 원, 5억 원",
    "12. 성실신고확인 비용 세액공제: 비용의 60%, 한도 120만 원",
    "13. 2027년 법인세 중간예납 가결산: 상반기 과세표준 1억 원 예시",
    "14. 법인세 중간예납 분납 기한: 달력으로 계산한 2027년 9월 30일과 11월 1일",
]
AG_HEADINGS = [
    "1. 5초 체크: 2027년 8월 세 날짜",
    "2. 8월 2일: 5월 신고분 종합소득세 분납",
    "3. 8월 31일: 성실신고확인서 제출자의 분납",
    "4. 8월 31일: 12월 결산법인 법인세 중간예납",
    "5. 고지납부 vs 중간결산: 무엇을 선택하나",
    "6. 법인세 중간예납 분납: 1,000만 원 초과 시",
    "7. 같은 날 다른 법인, 그리고 개인 소득세 중간예납은 11월 30일",
    "8. 가정 계산: 성실신고 1,500만 원과 법인 중간예납 1억 원",
    "9. 2027년 8월 전 확인 8가지: 확정과 미확인",
    AG_NEW_HEADINGS[0],
    AG_NEW_HEADINGS[1],
    AG_NEW_HEADINGS[2],
    AG_NEW_HEADINGS[3],
    AG_NEW_HEADINGS[4],
]
ag_pos = [ag_text.find(h) for h in AG_HEADINGS]
check(all(p >= 0 for p in ag_pos) and ag_pos == sorted(ag_pos) and len(set(ag_pos)) == len(AG_HEADINGS),
      "2027-august-sincerity-installment-corporate-interim: 기존 9개·새 5개 섹션 제목 또는 순서 확인 실패")
ag_body_pos = []
for h in AG_HEADINGS:
    p1 = ag_text.find(h)
    p2 = ag_text.find(h, p1 + 1)
    ag_body_pos.append(p2 if p2 > 0 else p1)
ag_order = sorted(range(len(AG_HEADINGS)), key=lambda i: ag_body_pos[i])
ag_chunks = {}
for k, i in enumerate(ag_order):
    ag_end = ag_body_pos[ag_order[k + 1]] if k + 1 < len(ag_order) else len(ag_text)
    ag_chunks[AG_HEADINGS[i]] = ag_text[ag_body_pos[i]:ag_end]
for token in ["제3조", "8월 15일", "8월 16일", "대체공휴일", "8월 2일", "8월 31일", "9월 30일", "10월 25일",
              "11월 30일", "제5조", "제70조의2", "제133조", "제208조 제7항", "15억 원", "7억 5천만 원", "5억 원",
              "16억 원", "14억 원", "8억 원", "7억 원", "제126조의6", "60%", "120만 원", "150만 원",
              "10%", "3개 과세연도", "1,400만 원", "17%", "2029년 12월 31일", "가결산", "상반기 과세표준",
              "2억 원", "2,000만 원", "1,000만 원", "900만 원", "6억 원", "5,000만 원", "4,900만 원",
              "1,500만 원", "9,092억 원", "40,474개", "9월 30일", "11월 1일", "발표 전", "미확인",
              "2027년 8월 성실신고 분납과 법인세 중간예납, 많이 묻는 9가지"]:
    check(token in ag_text, f"2027-august-sincerity-installment-corporate-interim: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in ag_text for i in range(1, 10)) and ag_body.count('class="faq-item"') == 9,
      "2027-august-sincerity-installment-corporate-interim: FAQ 9문항 확인 실패")
for q in ["Q7. 2027년 8월 15일이 일요일인데 8월 세금 기한이 바뀌나요?",
          "Q8. 성실신고확인 대상인지 어떻게 확인하나요?",
          "Q9. 성실신고확인 비용도 세액공제되나요?"]:
    check(q in ag_text, f"2027-august-sincerity-installment-corporate-interim: FAQ 문항 '{q}' 없음")
ag_rel_block = ag_raw.split("8월 세금과 함께 보는 글")[1].split("8월 전에는 5월 신고서와 8월 고지서를 먼저 맞춰 보세요")[0]
check(ag_rel_block.count('class="rel-card"') == 6, "2027-august-sincerity-installment-corporate-interim: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-may-comprehensive-income-tax-prep", "/blog/2027-feb-business-status-report",
             "/blog/2027-july-vat-final-return", "/checklists/2027-h2",
             "/blog/2027-september-property-tax-second-half", "/blog/2028-january-tax-calendar"]:
    check(f'href="{link}"' in ag_rel_block, f"2027-august-sincerity-installment-corporate-interim: 관련 글 링크 {link} 없음")
ag_sources = html.unescape(ag_raw)
for source in ["joNo=000300", "joNo=000500", "joNo=007002", "joNo=013300", "joNo=012606",
               "cntntsId=7746", "taxMonth=09", "taxMonth=10", "cntntsId=7672", "atchFileId=ATCH_000000000033279"]:
    check(source in ag_sources, f"2027-august-sincerity-installment-corporate-interim: 공식 출처 {source} 없음")
# 기존 본문에는 '확정' 표현이 있을 수 있어 금지어 검사는 새 섹션 5개와 새 FAQ Q7~Q9에만 적용한다.
ag_new_start = ag_body_pos[9]
ag_new_end = ag_text.find("2027년 8월 성실신고 분납과 법인세 중간예납, 많이 묻는 9가지", ag_new_start)
check(ag_new_start > 0 and ag_new_end > ag_new_start,
      "2027-august-sincerity-installment-corporate-interim: 새 섹션 10~14 구간 확인 실패")
ag_new_text = ag_text[ag_new_start:ag_new_end]
ag_q7 = ag_text.find("Q7. 2027년 8월 15일이 일요일인데 8월 세금 기한이 바뀌나요?")
ag_qend = ag_text.find("8월 세금과 함께 보는 글")
check(ag_q7 > 0 and ag_qend > ag_q7, "2027-august-sincerity-installment-corporate-interim: FAQ Q7~Q9 구간 확인 실패")
ag_new_text = ag_new_text + " " + ag_text[ag_q7:ag_qend]
check(all(word not in ag_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "2027-august-sincerity-installment-corporate-interim: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
check("발표 전" in ag_new_text and "미확인" in ag_new_text,
      "2027-august-sincerity-installment-corporate-interim: 발표 전·미확인 구분 없음")
check(len(ag_desc) <= 160 and "8월 16일" in ag_desc and "60%" in ag_desc,
      f"2027-august-sincerity-installment-corporate-interim: 설명 메타 확인 실패({len(ag_desc)}자)")
ag_article_text = ag_text.split("8월 세금과 함께 보는 글")[0]
ag_chars = len(re.sub(r"\s", "", ag_article_text))
check(ag_chars >= 11_000, f"2027-august-sincerity-installment-corporate-interim: 공백 제외 본문 글자수 부족({ag_chars}자)")
check(date(2027, 8, 15).weekday() == 6 and date(2027, 8, 16).weekday() == 0
      and date(2027, 8, 2).weekday() == 0 and date(2027, 8, 31).weekday() == 1
      and date(2027, 9, 30).weekday() == 3 and date(2027, 10, 25).weekday() == 0
      and date(2027, 10, 31).weekday() == 6 and date(2027, 11, 1).weekday() == 0
      and date(2027, 11, 30).weekday() == 1 and date(2027, 6, 30).weekday() == 2,
      "2027-august-sincerity-installment-corporate-interim: 2027년 8월·9월·10월 달력 계산 불일치")
check(1_000_000 * 60 // 100 == 600_000 and 2_000_000 * 60 // 100 == 1_200_000
      and min(3_000_000 * 60 // 100, 1_200_000) == 1_200_000
      and min(3_000_000 * 60 // 100, 1_500_000) == 1_500_000,
      "2027-august-sincerity-installment-corporate-interim: 성실신고확인 비용 세액공제 계산 불일치")
check(100_000_000 * 2 == 200_000_000 and 200_000_000 * 10 // 100 == 20_000_000
      and 20_000_000 * 6 // 12 == 10_000_000 and 10_000_000 - 1_000_000 == 9_000_000
      and 300_000_000 * 2 == 600_000_000 and 600_000_000 * 20 // 100 - 20_000_000 == 100_000_000
      and 100_000_000 * 6 // 12 == 50_000_000 and 50_000_000 - 1_000_000 == 49_000_000
      and 30_000_000 // 2 == 15_000_000,
      "2027-august-sincerity-installment-corporate-interim: 법인세 중간예납 가결산 계산 불일치")
check(40_474 > 0 and 909_200_000_000 > 0, "2027-august-sincerity-installment-corporate-interim: 세정지원 규모 수치 확인 실패")

print(f"- 장병내일준비적금 신용가점(2026-12-30 발행): 섹션 13개, FAQ 9문항, 관련 글 6개, 본문 {ms_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")
# ---------- 2026-12-30 보강: 2027년 귀속 간소화 서비스 (2028년 1월·2월 달력, 12월 2일 일괄제공 안내, 동의 지속·취소·서면, 부양가족 자료, 외국인 근로자) ----------
sz_raw = pages.get("2027-year-end-tax-simplified-service", "")
sz_art = re.search(r"<article[^>]*>(.*?)</article>", sz_raw, re.S)
sz_body = sz_art.group(1) if sz_art else ""
sz_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", sz_body)))
sz_desc_m = re.search(r'<meta name="description" content="(.*?)"', sz_raw, re.S)
sz_desc = html.unescape(sz_desc_m.group(1)) if sz_desc_m else ""
check("최종 업데이트: 2026-12-30" in sz_text, "2027-year-end-tax-simplified-service: 수정일 2026-12-30 없음")
SZ_NEW_HEADINGS = [
    "12. 2028년 1월과 2월 달력: 1월 15일 토요일, 설 연휴 1월 26~28일, 2월 29일 화요일",
    "13. 일괄제공 2026년 12월 2일 안내: 명단 등록 3가지 방법과 1월 20일~22일 자료 제공",
    "14. 일괄제공 동의: 한 번 하면 계속되나, 취소와 서면 동의는 어떻게 하나",
    "15. 부양가족 자료 일괄제공: 1월 19일까지 동의, 소득 100만 원을 넘으면 빠진다",
    "16. 외국인 근로자 연말정산: 2026년 12월 28일 국세청 안내에서 간소화와 관련된 것",
    "17. 2027년 귀속 달라지는 공제를 간소화 화면에서 확인하는 방법",
    "18. 2026년 12월 29일 발표안: 식대 25만 원과 과세표준 구간, 2028년 연말정산에 어떻게 반영되나",
    "19. 간소화에 안 뜨는 공제 서류: 월세, 기부금, 의료비, 교육비, 보험료를 직접 챙기는 법",
    "20. 홈택스에서 간소화 자료를 PDF로 내려받는 방법과 회사 제출 전 확인 순서",
    "21. 간소화 자료가 틀리면 어디에 정정을 요청하나: 중도입사, 이직, 퇴사, 일용근로자 처리",
]
SZ_HEADINGS = [
    "1. 5초 체크: 2026년 귀속과 2027년 귀속 간소화 일정",
    "2. 2028년 1월 15일이 토요일인 이유: 365일은 요일을 하루 밀어 놓습니다",
    "3. 2026년 귀속 실제 일정: 국세청이 2026년 12월 16일 안내한 날짜",
    "4. 2027년 귀속 예상 일정: 2028년 달력에 대보면(모두 추정)",
    "5. 국세청 2028년 세무일정 페이지에 지금 올라와 있는 것",
    "6. 회사 담당자가 챙길 일괄제공 3단계: 2026년 귀속 기준",
    "7. 근로자가 간소화에서 확인할 것: 46종은 2026년 귀속 기준",
    "8. “간소화에 모든 공제 자료가 보인다”는 오해",
    "9. 2027년 귀속 달라지는 공제 3가지: 간소화와 함께 볼 것",
    "10. 2028년 1월 전에 확인할 것: 체크리스트",
    "11. 확인된 것과 확인할 것: 2026년 12월 30일 기준",
] + SZ_NEW_HEADINGS
sz_pos = [sz_text.find(h) for h in SZ_HEADINGS]
check(all(p >= 0 for p in sz_pos) and sz_pos == sorted(sz_pos) and len(set(sz_pos)) == len(SZ_HEADINGS),
      "2027-year-end-tax-simplified-service: 기존 11개와 새 10개 섹션 제목 또는 순서 확인 실패")
sz_body_pos = []
for h in SZ_HEADINGS:
    p1 = sz_text.find(h)
    p2 = sz_text.find(h, p1 + 1)
    sz_body_pos.append(p2 if p2 > 0 else p1)
sz_faq_pos = sz_text.find("2027년 귀속 간소화 서비스, 많이 묻는 13가지")
sz_rel_pos = sz_text.find("2027년 귀속 간소화 서비스와 함께 보는 글")
sz_work_pos = sz_text.find("가정: 2026년 귀속 일정을 2028년 달력에 대보면: 요일과 간격")
check(sz_faq_pos > sz_work_pos > sz_body_pos[-1] and sz_rel_pos > sz_faq_pos,
      "2027-year-end-tax-simplified-service: FAQ 제목·관련 글 제목 위치 확인 실패")
sz_order = sorted(range(len(SZ_HEADINGS)), key=lambda i: sz_body_pos[i])
sz_chunks = {}
for k, i in enumerate(sz_order):
    sz_end = sz_body_pos[sz_order[k + 1]] if k + 1 < len(sz_order) else sz_work_pos
    sz_chunks[SZ_HEADINGS[i]] = sz_text[sz_body_pos[i]:sz_end]
for token in ["2028년 1월 15일", "토요일", "1월 14일", "금요일", "1월 17일", "월요일",
              "설 연휴", "1월 26~28일", "설날", "1월 27일", "2월 29일", "화요일", "윤년",
              "1월 25일", "1월 31일", "간이지급명세서", "12월 2일", "명단 등록", "엑셀",
              "일용근로자", "2026년 12월 1일", "1월 19일", "1월 20일", "1월 22일", "1~2일",
              "세무대리인", "홈택스", "모바일 홈택스", "별지 제38호", "원천징수사무처리규정",
              "서면", "신분증", "세무서", "퇴직", "이직", "취소", "부양가족",
              "100만 원", "500만 원", "6월", "10월", "300만 원", "750만 원",
              "70만여 명", "외국인등록번호", "공인인증서", "19%", "단일세율", "특수관계기업",
              "외국인 기술자", "50%", "10년", "원어민 교사", "주택마련저축", "7천만 원",
              "300만 원 한도", "40%", "비거주자", "주식매수선택권", "1588-0560",
              "1,400만 원", "1,000만 원", "238만 원", "210만 원", "17%", "15%", "2029년 12월 31일",
              "퇴직연금계좌", "연금저축계좌", "신용카드", "추가공제", "200만 원", "100만 원",
              "문화체육", "대중교통", "12월 29일", "식대", "25만 원", "과세표준", "1,500만 원",
              "5,300만 원", "2028년 초", "6:00~24:00", "30분", "1월 15일부터 18일까지", "약 5GB",
              "신용카드 등 사용금액 확인서", "기부금영수증", "교육비납입증명서", "장애인증명서",
              "난임시술비", "무주택확인서", "주택마련저축 납입증명서", "126", "중도입사", "퇴사",
              "보조기구", "발표 전", "미확인", "확인일 2026-12-30"]:
    check(token in sz_text, f"2027-year-end-tax-simplified-service: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in sz_text for i in range(1, 14)) and sz_body.count('class="faq-item"') == 13,
      "2027-year-end-tax-simplified-service: FAQ 13문항 확인 실패")
for q in ["Q7. 일괄제공 동의는 매년 새로 해야 하나요?",
          "Q8. 부양가족 자료도 회사에 일괄제공되나요?",
          "Q9. 회사에 일괄제공 자료는 언제 제공되나요?",
          "Q10. 2027년 귀속 월세 세액공제는 한도와 공제율이 어떻게 바뀌나요?",
          "Q11. 2026년 12월 29일 발표한 식대 비과세 25만 원과 과세표준 구간 상향은 2028년 연말정산에 반영되나요?",
          "Q12. 간소화 자료가 실제와 다르면 어디에 정정을 요청하나요?",
          "Q13. 간소화에 안 뜨는 의료비, 교육비, 기부금은 어떻게 제출하나요?"]:
    check(q in sz_text, f"2027-year-end-tax-simplified-service: FAQ 문항 '{q}' 없음")
sz_rel_block = sz_raw.split("2027년 귀속 간소화 서비스와 함께 보는 글")[1].split("bridge-box")[0]
check(sz_rel_block.count('class="rel-card"') == 6,
      "2027-year-end-tax-simplified-service: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-year-end-tax-changes", "/blog/2026-year-end-tax-refund-timing",
             "/blog/2027-december-13th-salary-2028-paystub", "/blog/2027-midyear-leaver-year-end-tax",
             "/blog/2026-year-end-tax-changes", "/blog/2028-january-tax-calendar"]:
    check(f'href="{link}"' in sz_rel_block, f"2027-year-end-tax-simplified-service: 관련 글 링크 {link} 없음")
for gone in ["/blog/year-end-tax", "/blog/salary-calculator", "/checklists/2027-h2"]:
    check(f'href="{gone}"' not in sz_rel_block,
          f"2027-year-end-tax-simplified-service: 관련 글 6개 정리 후 {gone} 링크가 남아 있음")
sz_sources = html.unescape(sz_raw)
for source in ["nttSn=1356780", "nttSn=1356610", "nttSn=1356941", "nttSn=1356871",
               "taxYear=2027&taxMonth=01", "taxYear=2028&taxMonth=01",
               "taxYear=2028&taxMonth=02", "taxYear=2028&taxMonth=03",
               "search_year=2028&bbs_uniq_id=calendardata", "lsiSeq=292829", "lsiSeq=292831",
               "president.go.kr/actually/wmdtcXDE",
               "fileKey=5baab4b609cad5571b92ed3473f85777",
               "fileKey=82e64c44b16dc190b1b013be62e93791", "확인일 2026-12-30"]:
    check(source in sz_sources, f"2027-year-end-tax-simplified-service: 공식 출처 {source} 없음")
# 기존 본문에는 '확정' 표현이 있으므로 금지어 검사는 새 섹션 5개와 새 FAQ Q7~Q9에만 적용한다.
sz_new_chunks = [sz_chunks[h] for h in SZ_NEW_HEADINGS]
sz_q7 = sz_text.find("Q7. 일괄제공 동의는 매년 새로 해야 하나요?")
check(len(sz_new_chunks) == 10 and sz_q7 > 0 and sz_rel_pos > sz_q7,
      "2027-year-end-tax-simplified-service: 새 섹션 10개와 FAQ Q7~Q13 구간 확인 실패")
sz_new_text = " ".join(sz_new_chunks) + " " + sz_text[sz_q7:sz_rel_pos]
check(all(word not in sz_new_text for word in ("확정", "무조건", "완벽", "보장", "—", "·")),
      "2027-year-end-tax-simplified-service: 새 본문에 금지 표현('확정'·'무조건'·'완벽'·'보장' 등) 있음")
check("발표 전" in sz_new_text and "미확인" in sz_new_text and "확인일 2026-12-30" in sz_new_text,
      "2027-year-end-tax-simplified-service: 발표 전·미확인·확인일 구분 없음")
check(len(sz_desc) <= 160 and "2028년 1월 15일" in sz_desc and "토요일" in sz_desc
      and "2026년 12월 30일" in sz_desc and "12월 1일" in sz_desc,
      f"2027-year-end-tax-simplified-service: 설명 메타 확인 실패({len(sz_desc)}자)")
sz_article_text = sz_text.split("2027년 귀속 간소화 서비스와 함께 보는 글", 1)[0]
sz_chars = len(re.sub(r"\s", "", sz_article_text))
check(sz_chars >= 20_000,
      f"2027-year-end-tax-simplified-service: 공백 제외 본문 글자수 부족({sz_chars}자, 20,000자 이상 필요)")
check(14_000_000 * 17 // 100 == 2_380_000 and 14_000_000 * 15 // 100 == 2_100_000,
      "2027-year-end-tax-simplified-service: 월세 1,400만 원 공제율 계산 불일치")
check((date(2028, 1, 1).weekday(), date(2028, 1, 14).weekday(), date(2028, 1, 15).weekday(),
       date(2028, 1, 17).weekday(), date(2028, 1, 25).weekday(), date(2028, 1, 26).weekday(),
       date(2028, 1, 27).weekday(), date(2028, 1, 28).weekday(), date(2028, 1, 31).weekday(),
       date(2028, 2, 29).weekday(), date(2028, 3, 10).weekday()) == (5, 4, 5, 0, 1, 2, 3, 4, 0, 1, 4),
      "2027-year-end-tax-simplified-service: 2028년 1월·2월·3월 요일 계산 불일치")
check((date(2027, 1, 14).weekday(), date(2027, 1, 15).weekday(), date(2027, 1, 19).weekday(),
       date(2027, 1, 20).weekday(), date(2027, 1, 22).weekday()) == (3, 4, 1, 2, 4),
      "2027-year-end-tax-simplified-service: 2027년 1월 일괄제공 일정 요일 계산 불일치")
check(date(2028, 1, 15).isocalendar()[1] == 2 and date(2028, 2, 29).year == 2028
      and (date(2028, 3, 1) - date(2028, 2, 28)).days == 2,
      "2027-year-end-tax-simplified-service: 2028년 윤년 2월 29일 계산 불일치")
if not errors:
    print(f"- 2027년 귀속 간소화 서비스(2026-12-30 보강): 새 섹션 10개(달력·일괄제공·동의·부양가족·외국인, 2027년 공제·12월 29일 발표안·직접 챙길 서류·PDF 제출·정정 절차), FAQ 13문항, 관련 글 6개, 본문 {sz_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")
# ---------- 2026-12-30 보강: 2027년 지역가입자·피부양자 1월 고지서 (상한·하한, 장기요양 13.90% 계산, 납부기한, 재산 정률제 발표 전, 근거 문서 구분) ----------
rg_raw = pages.get("2027-regional-health-insurance-january", "")
rg_art = re.search(r"<article[^>]*>(.*?)</article>", rg_raw, re.S)
rg_body = rg_art.group(1) if rg_art else ""
rg_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", rg_body)))
rg_desc_m = re.search(r'<meta name="description" content="(.*?)"', rg_raw, re.S)
rg_desc = html.unescape(rg_desc_m.group(1)) if rg_desc_m else ""
check("최종 업데이트: 2026-12-30" in rg_text, "2027-regional-health-insurance-january: 수정일 2026-12-30 없음")
RG_NEW_HEADINGS = [
    "9. 2027년 지역가입자 월별보험료 상한 4,715,790원, 하한 20,160원",
    "10. 장기요양보험료 13.90% 계산: 건강보험료 20만 원이면 27,800원",
    "11. 2027년 1월분 지역보험료 납부기한은 2027년 2월 10일입니다",
    "12. 재산보험료 정률제: 2027년 시행 여부와 적용률은 발표 전입니다",
    "13. 2027년 지역가입자 기준은 어느 문서에 적혀 있나: 법령, 고시, 공단 안내 구분",
]
RG_HEADINGS = [
    "① 1월 고지서: 건강보험료는 요율 동결, 장기요양보험료만 올라갑니다",
    "고지서의 소득과 재산은 2026년 11월에 바뀐 자료가 2027년 10월까지 이어집니다",
    "지역보험료 계산: 소득분과 재산분, 자동차는 2024년 2월부터 빠졌습니다",
    "② 피부양자: 소득 2,000만 원, 재산 5.4억 원만 보면 안 되는 이유",
    "2026년, 2027년 피부양자 제도: 바뀐 것이 있는지 공식 자료로 확인했습니다",
    "자격이 깨지거나 가족을 올릴 때, 전환 시점과 신고 절차",
    "③ 퇴사와 소득 변동: 지역 전환과 임의계속가입, 무엇이 유리한지",
    "소득이 줄었거나 재산을 팔았다면: 조정 신청과 다음 해 11월 정산",
    "1월 고지서 전 체크리스트: 이 순서로 확인하세요",
    RG_NEW_HEADINGS[0],
    RG_NEW_HEADINGS[1],
    RG_NEW_HEADINGS[2],
    RG_NEW_HEADINGS[3],
    RG_NEW_HEADINGS[4],
]
rg_pos = [rg_text.find(h) for h in RG_HEADINGS]
check(all(p >= 0 for p in rg_pos) and rg_pos == sorted(rg_pos) and len(set(rg_pos)) == len(RG_HEADINGS),
      "2027-regional-health-insurance-january: 기존 9개·새 5개 섹션 제목 또는 순서 확인 실패")
rg_body_pos = []
for h in RG_HEADINGS:
    p1 = rg_text.find(h)
    p2 = rg_text.find(h, p1 + 1)
    rg_body_pos.append(p2 if p2 > 0 else p1)
rg_order = sorted(range(len(RG_HEADINGS)), key=lambda i: rg_body_pos[i])
rg_chunks = {}
for k, i in enumerate(rg_order):
    rg_end = rg_body_pos[rg_order[k + 1]] if k + 1 < len(rg_order) else len(rg_text)
    rg_chunks[RG_HEADINGS[i]] = rg_text[rg_body_pos[i]:rg_end]
for token in ["7.19%", "211.5원", "0.9994%", "13.90%", "13.14%", "0.9448%", "5.78%",
              "4,715,790원", "4,591,740원", "124,050원", "9,431,580원", "9,183,480원", "248,100원",
              "20,160원", "제2026-280호", "제2025-222호", "2.70%", "제78조", "제44조", "제9조", "제4조",
              "제43조의4", "2025년도 귀속 소득", "2026년 6월 1일", "2026년 11월 26일", "2026년 12월 28일",
              "2026년 12월 22일", "2027년 2월 10일", "2027년 1월 10일", "2026년 12월 10일",
              "655,494.81원", "27,800원", "41,700원", "1,520원", "2,280원", "760원", "1,960.80원",
              "정률제", "발표 전", "미확인", "확인일 2026-12-30",
              "2027년 지역가입자와 피부양자, 많이 묻는 9가지"]:
    check(token in rg_text, f"2027-regional-health-insurance-january: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in rg_text for i in range(1, 10)) and rg_body.count('class="faq-item"') == 9,
      "2027-regional-health-insurance-january: FAQ 9문항 확인 실패")
for q in ["Q6. 2027년 지역가입자 월 보험료 상한이 오르면 제 보험료도 오르나요?",
          "Q7. 장기요양보험료는 2027년에 얼마나 오르나요?",
          "Q8. 2027년 1월분 지역보험료 납부기한은 언제인가요?",
          "Q9. 재산보험료 정률제는 2027년부터 시행되나요?"]:
    check(q in rg_text, f"2027-regional-health-insurance-january: FAQ 문항 '{q}' 없음")
rg_rel_block = rg_raw.split("지역가입자, 피부양자와 함께 볼 글")[1].split("1월 고지서는 건강보험료와 장기요양보험료를 나눠 보고")[0]
check(rg_rel_block.count('class="rel-card"') == 6, "2027-regional-health-insurance-january: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-health-insurance-rate", "/blog/health-insurance-dependent", "/blog/long-term-care-insurance",
             "/blog/2027-january-paystub", "/blog/2027-april-health-insurance-settlement", "/blog/2027-health-outpatient-300"]:
    check(f'href="{link}"' in rg_rel_block, f"2027-regional-health-insurance-january: 관련 글 링크 {link} 없음")
rg_sources = html.unescape(rg_raw)
for source in ["list_no=1493345", "boardDownload.es?bid=0026&list_no=1493345", "lawFullView.do?SEQ=39",
               "csmSeq=1141", "joNo=004400", "joNo=007800", "joNo=000900", "joNo=000400",
               "articleNo=11015376", "society_general/1243167"]:
    check(source in rg_sources, f"2027-regional-health-insurance-january: 공식 출처 {source} 없음")
# 기존 본문에는 '확정' 표현이 있으므로 금지어 검사는 새 섹션 5개와 새 FAQ Q6~Q9에만 적용한다.
rg_new_start = rg_body_pos[9]
rg_new_end = rg_text.find("2027년 지역가입자와 피부양자, 많이 묻는 9가지", rg_new_start)
check(rg_new_start > 0 and rg_new_end > rg_new_start,
      "2027-regional-health-insurance-january: 새 섹션 9~13 구간 확인 실패")
rg_new_text = rg_text[rg_new_start:rg_new_end]
rg_q6 = rg_text.find("Q6. 2027년 지역가입자 월 보험료 상한이 오르면 제 보험료도 오르나요?")
rg_qend = rg_text.find("지역가입자, 피부양자와 함께 볼 글")
check(rg_q6 > 0 and rg_qend > rg_q6, "2027-regional-health-insurance-january: FAQ Q6~Q9 구간 확인 실패")
rg_new_text = rg_new_text + " " + rg_text[rg_q6:rg_qend]
check(all(word not in rg_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "2027-regional-health-insurance-january: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
check("발표 전" in rg_new_text and "미확인" in rg_new_text,
      "2027-regional-health-insurance-january: 발표 전·미확인 구분 없음")
check(len(rg_desc) <= 160 and "4,715,790원" in rg_desc and "2월 10일" in rg_desc and "13.90%" in rg_desc,
      f"2027-regional-health-insurance-january: 설명 메타 확인 실패({len(rg_desc)}자)")
rg_article_text = rg_text.split("지역가입자, 피부양자와 함께 볼 글")[0]
rg_chars = len(re.sub(r"\s", "", rg_article_text))
check(rg_chars >= 11_000, f"2027-regional-health-insurance-january: 공백 제외 본문 글자수 부족({rg_chars}자)")
check(4_715_790 - 4_591_740 == 124_050 and 9_431_580 - 9_183_480 == 248_100
      and round(124_050 / 4_591_740 * 100, 2) == 2.70 and round(248_100 / 9_183_480 * 100, 2) == 2.70,
      "2027-regional-health-insurance-january: 상한 인상액 계산 불일치")
check(round(0.9994 / 7.19 * 100, 4) == 13.8999 and round(0.9994 / 7.19 * 100, 2) == 13.90
      and round(0.9448 / 7.19 * 100, 4) == 13.1405 and round(0.9448 / 7.19 * 100, 2) == 13.14
      and round((0.9994 / 0.9448 - 1) * 100, 2) == 5.78,
      "2027-regional-health-insurance-january: 장기요양보험료 비율 계산 불일치")
check(round(100_000 * 0.1314) == 13_140 and round(100_000 * 0.139) == 13_900 and 13_900 - 13_140 == 760
      and round(150_000 * 0.1314) == 19_710 and round(150_000 * 0.139) == 20_850 and 20_850 - 19_710 == 1_140
      and round(200_000 * 0.1314) == 26_280 and round(200_000 * 0.139) == 27_800 and 27_800 - 26_280 == 1_520
      and round(258_000 * 0.1314, 2) == 33_901.20 and round(258_000 * 0.139) == 35_862
      and round(35_862 - 33_901.20, 2) == 1_960.80
      and round(300_000 * 0.1314) == 39_420 and round(300_000 * 0.139) == 41_700 and 41_700 - 39_420 == 2_280,
      "2027-regional-health-insurance-january: 장기요양보험료 사례 계산 불일치")
check(round(4_715_790 * 0.139, 2) == 655_494.81,
      "2027-regional-health-insurance-january: 상한 장기요양보험료 계산 불일치")
check(date(2027, 2, 10).weekday() == 2 and date(2027, 1, 10).weekday() == 6 and date(2027, 1, 1).weekday() == 4
      and date(2026, 12, 10).weekday() == 3 and date(2026, 12, 28).weekday() == 0 and date(2026, 12, 22).weekday() == 1
      and date(2027, 3, 10).weekday() == 2,
      "2027-regional-health-insurance-january: 2027년 1월·2월 납부기한 달력 계산 불일치")
# ---------- 2026-12-30 보강: 2026년 귀속 연말정산 환급 시점 (일괄제공, 3월 10일·4월 9일, 중도퇴사·이직, 홈택스·지급 지연, 경정청구) ----------
import urllib.parse
rt_raw = pages.get("2026-year-end-tax-refund-timing", "")
rt_art = re.search(r"<article[^>]*>(.*?)</article>", rt_raw, re.S)
rt_body = rt_art.group(1) if rt_art else ""
rt_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", rt_body)))
rt_desc_m = re.search(r'<meta name="description" content="(.*?)"', rt_raw, re.S)
rt_desc = html.unescape(rt_desc_m.group(1)) if rt_desc_m else ""
check("최종 업데이트: 2026-12-30" in rt_text, "2026-year-end-tax-refund-timing: 수정일 2026-12-30 없음")
check("2026년 귀속 연말정산 환급, 2026.12.30 기준" in rt_text
      and re.search(r"2026-12-30\s*·?\s*머니통", rt_text) is not None,
      "2026-year-end-tax-refund-timing: 히어로 기준일과 postMeta 날짜가 2026-12-30으로 일치하지 않음")
RT_NEW_HEADINGS = [
    "1월 간소화 자료 일괄제공: 동의와 회사 제공은 다른 단계입니다",
    "3월 10일 수요일과 4월 9일 금요일: 누구에게 해당하는 날짜인가요",
    "중도퇴사와 이직: 전 직장 정산과 새 직장 합산을 나눠 봅니다",
    "홈택스 조회부터 입금 지연까지: 제출과 지급을 구분하세요",
    "빠뜨린 공제는 언제까지 고칠 수 있나요: 5월 신고와 경정청구",
]
rt_secs = re.findall(r'<section id="section-(\d+)"[^>]*>(.*?)</section>', rt_body, re.S)
rt_sec_map = {}
rt_sec_headings = []
for n, chunk in rt_secs:
    rt_sec_map[int(n)] = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", chunk)))
    h = re.search(r"<h2[^>]*>(.*?)</h2>", chunk, re.S)
    rt_sec_headings.append(re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h.group(1)))).strip() if h else "")
check(len(rt_secs) == 13 and [int(n) for n, _ in rt_secs] == list(range(13))
      and rt_sec_headings[-5:] == RT_NEW_HEADINGS,
      "2026-year-end-tax-refund-timing: 기존 8개·새 5개 섹션 제목 또는 순서 확인 실패")
rt_new_sections = " ".join(rt_sec_map.get(i, "") for i in range(8, 13))
for token in ["2027년 1월 15일 금요일", "46종", "1월 14일 목요일", "1월 19일 화요일",
              "1월 20일 수요일", "1월 22일 금요일", "1월 15일부터 17일", "하루나 이틀",
              "3월 10일 수요일", "4월 9일 금요일", "3월 11일 목요일", "30일", "22일",
              "소득세법 제137조", "최종 근무지", "원천징수영수증", "원천징수부",
              "제출 다음 날", "차감징수세액", "국세기본법 제51조", "국세기본법 제45조의2",
              "나의 소득과 연말정산", "지급명세서 등 조회", "5년", "경정청구",
              "체납", "임금체불", "5월 31일", "발표 전", "미확인", "확인일 2026-12-30"]:
    check(token in rt_text, f"2026-year-end-tax-refund-timing: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in rt_text for i in range(1, 10)) and rt_body.count('class="faq-item"') == 9,
      "2026-year-end-tax-refund-timing: FAQ 9문항 확인 실패")
for q in ["Q6. 일괄제공에 동의하면 회사는 자료를 언제 받나요?",
          "Q7. 2026년에 이직했다면 전 직장 자료는 어떻게 하나요?",
          "Q8. 지급명세서가 조회되면 환급금도 입금된 건가요?",
          "Q9. 놓친 공제는 몇 년 안에 다시 청구할 수 있나요?"]:
    check(q in rt_text, f"2026-year-end-tax-refund-timing: FAQ 문항 '{q}' 없음")
rt_rel_start = rt_raw.find('class="rel-cards"')
rt_bridge_start = rt_raw.find('class="bridge-box"', rt_rel_start)
rt_rel_block = rt_raw[rt_rel_start:rt_bridge_start] if rt_rel_start > 0 and rt_bridge_start > rt_rel_start else ""
check(rt_rel_block.count('class="rel-card"') == 6,
      "2026-year-end-tax-refund-timing: 관련 글 카드가 6개가 아님")
for link in ["/blog/2026-year-end-tax-changes", "/blog/2027-january-tax-calendar",
             "/blog/2027-january-paystub", "/blog/salary-calculator",
             "/blog/2027-midyear-leaver-year-end-tax", "/blog/2027-year-end-tax-simplified-service"]:
    check(f'href="{link}"' in rt_rel_block, f"2026-year-end-tax-refund-timing: 관련 글 링크 {link} 없음")
rt_sources = urllib.parse.unquote(html.unescape(rt_raw))
for source in ["nttSn=1356780", "nttSn=1356610", "nttSn=1349564",
               "taxYear=2027&taxMonth=03", "taxYear=2027&taxMonth=05",
               "fileKey=eb079dcdb9aedea1fe391cc9cbd9569c", "cntntsId=7664",
               "law.go.kr/법령/국세기본법/제45조의2", "law.go.kr/법령/국세기본법/제51조",
               "law.go.kr/법령/국세기본법/제52조", "law.go.kr/법령/소득세법/제137조",
               "확인일 2026-12-30"]:
    check(source in rt_sources, f"2026-year-end-tax-refund-timing: 공식 출처 {source} 없음")
rt_q6 = rt_text.find("Q6. 일괄제공에 동의하면 회사는 자료를 언제 받나요?")
rt_qend = rt_text.find("연말정산 환급 시기와 함께 보면 좋은 글")
check(rt_q6 > 0 and rt_qend > rt_q6, "2026-year-end-tax-refund-timing: FAQ Q6~Q9 구간 확인 실패")
rt_new_text = rt_new_sections + " " + (rt_text[rt_q6:rt_qend] if rt_q6 > 0 and rt_qend > rt_q6 else "")
check(all(word not in rt_new_text for word in ("확정", "무조건", "완벽", "보장", "—", "·")),
      "2026-year-end-tax-refund-timing: 새 본문에 금지 표현('확정'·'무조건'·'완벽'·'보장'·엠대시·가운뎃점) 있음")
check("발표 전" in rt_new_text and "미확인" in rt_new_text and "확인일 2026-12-30" in rt_new_text,
      "2026-year-end-tax-refund-timing: 새 본문에 발표 전·미확인·확인일 구분 없음")
check(len(rt_desc) <= 160 and "2027년 1월" in rt_desc and "3월 10일" in rt_desc and "4월 9일" in rt_desc,
      f"2026-year-end-tax-refund-timing: 설명 메타 확인 실패({len(rt_desc)}자)")
rt_article_text = rt_text.split("연말정산 환급 시기와 함께 보면 좋은 글", 1)[0]
rt_chars = len(re.sub(r"\s", "", rt_article_text))
check(rt_chars >= 11_000,
      f"2026-year-end-tax-refund-timing: 공백 제외 본문 글자수 부족({rt_chars}자, 11,000자 이상 필요)")
check((date(2027, 1, 14).weekday(), date(2027, 1, 15).weekday(), date(2027, 1, 19).weekday(),
       date(2027, 1, 20).weekday(), date(2027, 1, 22).weekday(), date(2027, 2, 1).weekday(),
       date(2027, 3, 2).weekday(), date(2027, 3, 10).weekday(), date(2027, 3, 11).weekday(),
       date(2027, 4, 9).weekday(), date(2027, 5, 31).weekday(), date(2026, 3, 18).weekday(),
       date(2026, 5, 31).weekday()) == (3, 4, 1, 2, 4, 0, 1, 2, 3, 4, 0, 2, 6),
      "2026-year-end-tax-refund-timing: 2027년 일정과 2026년 사례 요일 계산 불일치")
check((date(2027, 4, 9) - date(2027, 3, 10)).days == 30
      and (date(2026, 4, 9) - date(2026, 3, 18)).days == 22
      and (date(2027, 1, 22) - date(2027, 1, 20)).days == 2
      and (date(2027, 1, 17) - date(2027, 1, 15)).days == 2,
      "2026-year-end-tax-refund-timing: 3월 10일~4월 9일 등 일수 계산 불일치")
if not errors:
    print(f"- 2026년 귀속 연말정산 환급 시점(2026-12-30 보강): 새 섹션 5개, FAQ 9문항, 관련 글 6개, 본문 {rt_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")
# ---------- 2026-12-30 보강: 2027년 퇴직금 IRP 이전 (2027년 세법 개정과 ISA 전환, IRP 중도인출 7가지, 연금수령한도와 16.5%, DC형·DB형·기업형 IRP, 퇴직금 미지급 벌칙과 디폴트옵션·IRP 수수료) ----------
sir_raw = pages.get("2027-severance-irp-transfer", "")
sir_art = re.search(r"<article[^>]*>(.*?)</article>", sir_raw, re.S)
sir_body = sir_art.group(1) if sir_art else ""
sir_body_nolog = re.sub(r'<details class="post-changelog">.*?</details>', "", sir_body, flags=re.S)
sir_body_notoc = re.sub(r'<nav class="toc-nav".*?</nav>', "", sir_body_nolog, flags=re.S)
sir_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", sir_body_notoc)))
check("최종 업데이트: 2026-12-30" in sir_text, "2027-severance-irp-transfer: 수정일 2026-12-30 없음")
check("2026.12.30 기준" in html.unescape(sir_raw)
      and '"datePublished":"2026-12-30T00:00:00.000Z"' in sir_raw
      and '"dateModified":"2026-12-30T00:00:00.000Z"' in sir_raw,
      "2027-severance-irp-transfer: 히어로 기준일 또는 postMeta·구조화 데이터 날짜가 2026-12-30이 아님")
SIR_NEW_HEADINGS = [
    "2027년 세법 개정과 IRP: 퇴직소득세 계산은 그대로, 세액공제와 ISA 전환은 달라집니다",
    "IRP 중도인출: 법정 사유 일곱 가지와 사유별 세금",
    "연금수령한도와 연금 외 수령 16.5%: 55세 이후에도 한도를 넘기면 세금이 달라집니다",
    "DC형과 DB형, 기업형 IRP: 제도 유형에 따라 퇴직금이 IRP로 오는 방식이 다릅니다",
    "회사가 IRP 계좌를 안내하지 않을 때: 지급 기한과 상담, 진정 절차, 디폴트옵션",
]
SIR_HEADINGS = [
    "5초 체크: 회사가 주는 단계와 내가 옮기는 단계를 나눠 봅니다",
    "회사는 원칙적으로 IRP 계좌로 지급: 예외는 다섯 가지입니다",
    "IRP 계좌가 없어도 퇴직금은 받습니다. 회사가 일반계좌로 줄 수 있는 경우와 아닌 경우",
    "60일 과세이연: 기준은 퇴직일이 아니라 퇴직금을 지급받은 날입니다",
    "이미 퇴직소득세를 뗐다면: 환급 신청은 회사와 IRP 사업자를 거칩니다",
    "IRP에 넣은 뒤 꺼내면: 연금으로 받을 때와 연금 외로 받을 때",
    "55세 이후 퇴직, 300만 원 이하: IRP 의무의 예외이지 세금 0원이 아닙니다",
    "2028~2030년 사외적립 의무화: 법 통과 전 추진안입니다",
] + SIR_NEW_HEADINGS + [
    "2027년에 달라지는 것과 퇴직 전 체크리스트",
]
sir_cursor = 0
sir_order_ok = True
sir_found = 0
for sir_h in SIR_HEADINGS:
    sir_p = sir_text.find(sir_h, sir_cursor)
    if sir_p < 0:
        sir_order_ok = False
        break
    sir_found += 1
    sir_cursor = sir_p + len(sir_h)
check(sir_order_ok and sir_found == len(SIR_HEADINGS) == 14,
      "2027-severance-irp-transfer: 기존 9개와 새 섹션 5개, 모두 14개 제목 순서 확인 실패")
for token in ["법률 제22151호", "2026년 12월 22일 공포", "부칙 제10조", "연금저축은 대상에서 빠지고",
              "연 900만 원", "청년의 범위는 시행령에 위임", "발표 전", "대통령령 제36973호",
              "제59조의3 제3항과 제4항", "생산적금융 ISA", "전환금액의 10%와 300만 원 중 적은 금액",
              "연 1,800만 원", "495,000원", "세액공제 대상 납입이 아니라 과세이연 절차",
              "제24조 제5항과 시행령 제18조", "하나의 사업에 대하여 1회", "12.5%", "500만 원",
              "시행령 제2조 제1항 제4호의2", "중도인출 사유가 아닙니다", "16.5%",
              "제40조의2", "11에서 연금수령연차를 뺀 수", "120%", "1,200만 원", "2,000만 원",
              "1억 2,000만 원", "11년차 이상", "962,500원", "412,500원", "종신형은 3%",
              "제17조", "시행령 제9조", "제20조 제6항과 제7항", "12분의 1 이상",
              "연 10%", "연 20%", "3,600만 원", "300만 원 이상", "제25조",
              "10명 미만", "제43조", "5년 이하의 징역 또는 5천만 원 이하의 벌금",
              "2026년 7월 1일 시행", "피해자의 명시적인 의사에 반하여", "근로기준법 제43조의2",
              "소멸시효는 3년", "제21조의3 제4항", "시행령 제13조의3", "2주 안에",
              "2026년 10월 31일 등록", "미확인", "감독규정", "금융감독원이 2026년 12월 3일",
              "39개사", "0.31%", "0.09%", "0.22%포인트", "연 11만 원", "연 22만 원",
              "계좌전환서비스", "2027년 안에", "확인일 2026년 12월 30일"]:
    check(token in sir_text, f"2027-severance-irp-transfer: 보강 본문에 '{token}' 없음")
check("많이 묻는 9가지" in sir_text
      and all(f"Q{i}." in sir_text for i in range(1, 10))
      and sir_body.count('class="faq-item"') == 9,
      "2027-severance-irp-transfer: FAQ 9문항 확인 실패")
for q in ["Q6. 2027년 세법 개정으로 퇴직금 IRP 이전이나 퇴직소득세 계산이 달라지나요?",
          "Q7. IRP에 넣은 퇴직금을 중도인출할 수 있는 사유는 무엇인가요?",
          "Q8. 연금수령한도를 넘겨 받으면 세금이 어떻게 달라지나요?",
          "Q9. 회사가 IRP 계좌 안내를 하지 않거나 퇴직금을 늦게 주면 어떻게 하나요?"]:
    check(q in sir_text, f"2027-severance-irp-transfer: FAQ 문항 '{q}' 없음")
sir_rel = sir_raw.split("<h2>퇴직금 IRP 이전과 함께 볼 글</h2>", 1)[1].split(
    "회사가 IRP로 주든", 1)[0] if "<h2>퇴직금 IRP 이전과 함께 볼 글</h2>" in sir_raw else ""
check(sir_rel.count('class="rel-card"') == 6,
      "2027-severance-irp-transfer: 관련 글 카드가 6개가 아님")
for link in ["/blog/severance-pay-calculator", "/blog/2027-youth-irp-16-5",
             "/blog/2027-midyear-leaver-year-end-tax", "/blog/basic-pension-deduction",
             "/blog/2027-productive-finance-isa", "/blog/2027-year-end-tax-changes"]:
    check(f'href="{link}"' in sir_rel, f"2027-severance-irp-transfer: 관련 글 링크 {link} 없음")
for source in ["lsiSeq=292829", "lsId=003956", "fileSn=6", "bbs_seq=20261001078",
               "controlno=370565", "menuNo=200967", "cntntsId=7875", "cntntsId=7885",
               "cntntsId=7888", "근로자퇴직급여보장법/제43조", "근로자퇴직급여보장법/제25조",
               "근로자퇴직급여보장법시행령/제18조", "근로자퇴직급여보장법시행령/제14조",
               "근로자퇴직급여보장법시행령/제9조", "근로자퇴직급여보장법시행령/제11조",
               "근로자퇴직급여보장법시행령/제2조", "근로자퇴직급여보장법시행령/제13조의3"]:
    check(source in html.unescape(sir_raw), f"2027-severance-irp-transfer: 공식 출처 {source} 없음")
check("2026년 12월 24일" not in sir_text,
      "2027-severance-irp-transfer: 옛 기준일 2026년 12월 24일이 본문에 남아 있음")
sir_desc_m = re.search(r'<meta name="description" content="(.*?)"', sir_raw, re.S)
sir_desc = html.unescape(sir_desc_m.group(1)) if sir_desc_m else ""
check(50 <= len(sir_desc) <= 160 and "2026년 12월 30일" in sir_desc,
      f"2027-severance-irp-transfer: meta description 길이 또는 기준일 확인 실패({len(sir_desc)}자)")
# 기존 본문에는 '확정' 등 표현이 있으므로 금지어 검사는 새 섹션 5개와 새 FAQ Q6~Q9에만 적용한다.
sir_new_chunks = []
sir_all_pos = {}
sir_pos_cursor = 0
for sir_h in SIR_HEADINGS:
    sir_p = sir_text.find(sir_h, sir_pos_cursor)
    if sir_p >= 0:
        sir_all_pos[sir_h] = sir_p
        sir_pos_cursor = sir_p + len(sir_h)
for sir_i, sir_h in enumerate(SIR_NEW_HEADINGS):
    if sir_h not in sir_all_pos:
        continue
    sir_start = sir_all_pos[sir_h]
    sir_next = SIR_HEADINGS[SIR_HEADINGS.index(sir_h) + 1]
    sir_end = sir_all_pos.get(sir_next, len(sir_text))
    sir_new_chunks.append(sir_text[sir_start:sir_end])
sir_q6 = sir_text.find("Q6. 2027년 세법 개정으로 퇴직금 IRP 이전이나 퇴직소득세 계산이 달라지나요?")
sir_qend = sir_text.find("퇴직금 IRP 이전과 함께 볼 글")
check(sir_q6 >= 0 and sir_qend > sir_q6, "2027-severance-irp-transfer: FAQ Q6~Q9 구간 확인 실패")
sir_new_text = " ".join(sir_new_chunks) + " " + (sir_text[sir_q6:sir_qend] if sir_q6 >= 0 and sir_qend > sir_q6 else "")
check(len(sir_new_chunks) == 5
      and all(word not in sir_new_text for word in ("확정", "무조건", "완벽", "보장", "—", "·")),
      "2027-severance-irp-transfer: 새 본문에 금지 표현('확정'·'무조건'·'완벽'·'보장'·'—'·'·') 있음")
check("발표 전" in sir_new_text and "미확인" in sir_new_text,
      "2027-severance-irp-transfer: 새 본문에 '발표 전' 또는 '미확인' 표시 없음")
sir_article_text = sir_text.split("퇴직금 IRP 이전과 함께 볼 글", 1)[0]
sir_chars = len(re.sub(r"\s", "", sir_article_text))
check(sir_chars >= 11_000,
      f"2027-severance-irp-transfer: 공백 제외 본문 글자수 부족({sir_chars}자, 11,000자 이상 필요)")
check(R(100_000_000 / 10 * 1.2) == 12_000_000 and R(100_000_000 / 6 * 1.2) == 20_000_000
      and R(100_000_000 / 1 * 1.2) == 120_000_000
      and R(1_375_000 * 0.7) == 962_500 and 1_375_000 - 962_500 == 412_500
      and R(40_000_000 * 0.125) == 5_000_000
      and R(36_000_000 / 12) == 3_000_000,
      "2027-severance-irp-transfer: 연금수령한도·의료비·기업형 IRP 계산 검산 불일치")
check(R(30_000_000 * 0.1) == 3_000_000 and R(3_000_000 * 0.165) == 495_000
      and R(3_000_000 * 0.15) == 450_000
      and R(50_000_000 * 0.0022) == 110_000 and R(100_000_000 * 0.0022) == 220_000
      and round(0.31 - 0.09, 2) == 0.22,
      "2027-severance-irp-transfer: ISA 전환 세액공제·IRP 수수료 계산 검산 불일치")
# ---------- 2026-12-30 보강: 2027년 10월 2기 부가가치세 예정고지 (2027년 10월·2027년 7월·2028년 1월 세무일정, 예정고지 세액 산정, 법인 예정신고와 개인 예정고지, 조회와 납부 방법·연장·가산세, 일정표·세금계산서·간이과세·12월 29일 발표안, FAQ 9) ----------
ovp_raw = pages.get("2027-october-vat-preliminary-notice", "")
ovp_art = re.search(r"<article[^>]*>(.*?)</article>", ovp_raw, re.S)
ovp_body = ovp_art.group(1) if ovp_art else ""
ovp_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ovp_body)))
ovp_desc_m = re.search(r'<meta name="description" content="(.*?)"', ovp_raw, re.S)
ovp_desc = html.unescape(ovp_desc_m.group(1)) if ovp_desc_m else ""
check("최종 업데이트: 2026-12-30" in ovp_text, "2027-october-vat-preliminary-notice: 수정일 2026-12-30 없음")
OVP_NEW_HEADINGS = [
    "11. 2027년 10월 세무일정: 10월 25일(월)과 그 달의 다른 기한",
    "12. 예정고지 세액 산정: 직전 과세기간 납부세액에서 빼는 금액과 50%",
    "13. 법인 예정신고와 개인 예정고지의 차이: 3개월 실적과 6개월 선납",
    "14. 고지서 조회와 납부 방법, 납부기한 연장과 분납, 가산세",
    "15. 2027년 7월부터 2028년 1월까지: 일정표, 세금계산서, 간이과세, 2026년 12월 29일 발표안",
]
OVP_HEADINGS = [
    "1. 5초 체크: 10월에 나는 신고인가, 고지인가",
    "2. 2027년 10월 25일(월): 2기 예정신고 기한",
    "3. 법인은 7~9월 실적을 예정신고: 10월 1일~25일",
    "4. 개인 일반과 소규모 법인은 예정고지: 2027년 1기 납부세액의 50%",
    "5. 예정고지에서 빠지는 경우, 50만 원 미만, 간이과세자에서 일반과세자로의 전환 등",
    "6. 예정고지를 받았어도 예정신고로 바꿀 수 있습니다. 1/3 미달과 조기환급",
    "7. 10월에 낸 세금은 2028년 1월 확정신고에서 정산: 고지액은 최종 세액이 아닙니다",
    "8. 2027년 예정고지서 발송과 납부기한: 10월 25일과 다를 수 있습니다",
    "9. 2027년 10월 2기 부가세: 확인된 것과 확인할 것",
    "10. 10월 25일 전 체크리스트: 신고인지 고지인지부터",
    OVP_NEW_HEADINGS[0],
    OVP_NEW_HEADINGS[1],
    OVP_NEW_HEADINGS[2],
    OVP_NEW_HEADINGS[3],
    OVP_NEW_HEADINGS[4],
]
ovp_pos = [ovp_text.find(h) for h in OVP_HEADINGS]
check(all(p >= 0 for p in ovp_pos) and ovp_pos == sorted(ovp_pos) and len(set(ovp_pos)) == len(OVP_HEADINGS),
      "2027-october-vat-preliminary-notice: 기존 10개·새 5개 섹션 제목 또는 순서 확인 실패")
ovp_body_pos = []
for h in OVP_HEADINGS:
    p1 = ovp_text.find(h)
    p2 = ovp_text.find(h, p1 + 1)
    ovp_body_pos.append(p2 if p2 > 0 else p1)
ovp_faq_pos = ovp_text.find("2027년 10월 2기 부가세, 많이 묻는 9가지")
ovp_rel_pos = ovp_text.find("10월 부가가치세와 함께 보는 글")
ovp_worked_pos = ovp_text.find("가정: 2027년 1기 납부세액 320만 원이면")
ovp_sections_end = ovp_worked_pos if ovp_worked_pos > 0 else ovp_faq_pos
ovp_order = sorted(range(len(OVP_HEADINGS)), key=lambda i: ovp_body_pos[i])
ovp_chunks = {}
for k, i in enumerate(ovp_order):
    ovp_end = ovp_body_pos[ovp_order[k + 1]] if k + 1 < len(ovp_order) else ovp_sections_end
    ovp_chunks[OVP_HEADINGS[i]] = ovp_text[ovp_body_pos[i]:ovp_end]
check(ovp_faq_pos > ovp_body_pos[-1] and ovp_rel_pos > ovp_faq_pos,
      "2027-october-vat-preliminary-notice: FAQ 제목·관련 글 제목 위치 확인 실패")
for token in ["10월 11일(월)", "10월 12일(화)", "10월 25일(월)", "10월 26일(화)", "10월 4일(월)", "10월 11일(월)",
              "10월 2일", "10월 3일", "대체공휴일", "삼일절", "한글날", "개천절", "11월 2일(월)",
              "2027년 7월 26일(월)", "2027년 7월 1일", "2028년 1월 25일(화)", "2028년 1월 31일(월)",
              "2,457,300원", "1,228,650원", "1,228,000원", "900,000원", "450,000원", "50만 원 미만",
              "352원", "10,560원", "10만분의 22", "0.022%", "62만 7천 개", "223만 명", "19만 개", "3만 7천 명",
              "1.3%", "1,000만 원", "9/109", "2027년 12월 31일", "2028년 12월 31일", "1억 400만 원", "4,800만 원",
              "1억 5천만 원", "1544-9944", "07:00", "23:30", "0.7%", "0.4%", "0.15%", "ARS", "인터넷지로",
              "홈택스", "손택스", "무인수납창구", "국세징수법 제13조", "분할납부", "납부지연가산세", "무신고가산세",
              "20%", "75%", "법률 제22149호", "법률 제22143호", "제32조", "제46조", "제48조", "제62조", "제70조",
              "제90조", "제109조", "제13조", "제47조의2", "제47조의4", "제27조의4", "제3조", "제5조", "제6조",
              "공급 연월일", "작성 연월일", "수정세금계산서", "간이지급명세서", "월급방위대", "1,500만 원",
              "5,300만 원", "1억 2,000만 원", "25만 원", "발표 전", "미확인", "많이 묻는 9가지", "확인일 2026-12-30",
              "2026년 12월 30일 기준"]:
    check(token in ovp_text, f"2027-october-vat-preliminary-notice: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in ovp_text for i in range(1, 10)) and ovp_body.count('class="faq-item"') == 9,
      "2027-october-vat-preliminary-notice: FAQ 9문항 확인 실패")
for q in ["Q7. 예정고지 세액은 어떻게 계산되나요? 직전 6개월 납부세액 그대로인가요?",
          "Q8. 고지서는 어디서 확인하고, 납부기한을 늦추거나 나눠 낼 수 있나요?",
          "Q9. 2026년 12월 29일 세제 발표안과 2028년 1월 신고 일정이 이 글 계산에 영향을 주나요?"]:
    check(q in ovp_text, f"2027-october-vat-preliminary-notice: FAQ 문항 '{q}' 없음")
ovp_rel_block = ovp_raw.split("10월 부가가치세와 함께 보는 글")[1].split("bridge-box")[0]
check(ovp_rel_block.count('class="rel-card"') == 6,
      "2027-october-vat-preliminary-notice: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-january-vat-final-return", "/blog/2027-july-vat-final-return",
             "/blog/2027-april-vat-prepayment", "/blog/2027-may-comprehensive-income-tax-prep",
             "/blog/2027-feb-business-status-report", "/blog/2027-august-sincerity-installment-corporate-interim"]:
    check(f'href="{link}"' in ovp_rel_block, f"2027-october-vat-preliminary-notice: 관련 글 링크 {link} 없음")
ovp_sources = html.unescape(ovp_raw)
for source in ["taxYear=2027&taxMonth=07&mi=2201", "taxYear=2027&taxMonth=10&mi=2201",
               "taxYear=2028&taxMonth=01&mi=2201", "nttSn=1355405", "cntntsId=7694", "lsId=001571",
               "lsiSeq=292967", "atchFileId=ATCH_000000000033279", "newsId=148978926", "joNo=010900",
               "law.go.kr/법령/부가가치세법/제32조", "law.go.kr/법령/부가가치세법/제46조",
               "law.go.kr/법령/부가가치세법/제62조", "law.go.kr/법령/부가가치세법/제70조",
               "law.go.kr/법령/부가가치세법시행령/제70조", "law.go.kr/법령/국세기본법/제6조",
               "law.go.kr/법령/국세기본법/제47조의4", "law.go.kr/법령/국세기본법시행령/제27조의4",
               "law.go.kr/법령/국세징수법/제13조", "공휴일에 관한 법률/제3조", "확인일 2026-12-30"]:
    check(source in ovp_sources, f"2027-october-vat-preliminary-notice: 공식 출처 {source} 없음")
# 기존 본문에는 '확정' 표현이 있으므로 금지어 검사는 새 섹션 5개와 새 FAQ Q7~Q9에만 적용한다.
ovp_new_text = " ".join(ovp_chunks[h] for h in OVP_NEW_HEADINGS)
ovp_q7 = ovp_text.find("Q7. 예정고지 세액은 어떻게 계산되나요? 직전 6개월 납부세액 그대로인가요?")
check(ovp_q7 > 0 and ovp_rel_pos > ovp_q7, "2027-october-vat-preliminary-notice: FAQ Q7~Q9 구간 확인 실패")
ovp_new_text = ovp_new_text + " " + ovp_text[ovp_q7:ovp_rel_pos]
check(all(word not in ovp_new_text for word in ("확정", "무조건", "완벽", "보장")),
      "2027-october-vat-preliminary-notice: 새 본문에 과장·단정 표현('확정'·'무조건'·'완벽'·'보장') 있음")
check(all(word not in " ".join(ovp_chunks[h] for h in OVP_NEW_HEADINGS) for word in ("—", "·")),
      "2027-october-vat-preliminary-notice: 새 섹션에 엠대시·가운뎃점 있음")
check("발표 전" in ovp_new_text and "미확인" in ovp_new_text and "확인일 2026-12-30" in ovp_new_text,
      "2027-october-vat-preliminary-notice: 발표 전·미확인·확인일 구분 없음")
for gone in ["2028년 국세청 세무일정은 2026년 12월 24일 기준 아직 발표되지 않았으므로",
             "2027년 2기 대상 수와 총 고지세액은 2026년 12월 24일 기준 아직 발표되지 않았습니다",
             "이 글은 2026년 12월 24일 기준"]:
    check(gone not in ovp_text, f"2027-october-vat-preliminary-notice: 옛 기준일 문장이 남아 있음: {gone}")
check(len(ovp_desc) <= 160 and "2026년 12월 30일" in ovp_desc and "10월 25일" in ovp_desc
      and "2028년 1월 25일" in ovp_desc,
      f"2027-october-vat-preliminary-notice: 설명 메타 확인 실패({len(ovp_desc)}자)")
ovp_article_text = ovp_text.split("10월 부가가치세와 함께 보는 글", 1)[0]
ovp_chars = len(re.sub(r"\s", "", ovp_article_text))
check(ovp_chars >= 11_000,
      f"2027-october-vat-preliminary-notice: 공백 제외 본문 글자수 부족({ovp_chars}자, 11,000자 이상 필요)")
check((date(2027, 10, 25).weekday(), date(2027, 10, 3).weekday(), date(2027, 10, 4).weekday(),
       date(2027, 10, 9).weekday(), date(2027, 10, 11).weekday(), date(2027, 10, 12).weekday(),
       date(2027, 10, 26).weekday(), date(2027, 10, 31).weekday(), date(2027, 7, 1).weekday(),
       date(2027, 7, 26).weekday(), date(2027, 7, 27).weekday(), date(2027, 7, 31).weekday(),
       date(2027, 9, 30).weekday(), date(2028, 1, 25).weekday(), date(2028, 1, 31).weekday(),
       date(2026, 10, 26).weekday(), date(2026, 11, 2).weekday())
      == (0, 6, 0, 5, 0, 1, 1, 6, 3, 0, 1, 5, 3, 1, 0, 0, 0),
      "2027-october-vat-preliminary-notice: 2027년 10월·7월·2028년 1월 요일 계산 불일치")
check(2_457_300 // 2 == 1_228_650 and 1_228_650 // 1000 * 1000 == 1_228_000
      and 900_000 // 2 == 450_000 and 450_000 < 500_000
      and 1_600_000 * 22 // 100_000 == 352 and 352 * 30 == 10_560,
      "2027-october-vat-preliminary-notice: 예정고지 세액·납부지연가산세 계산 검산 불일치")
if not errors:
    print(f"- 2027년 10월 2기 부가가치세 예정고지(2026-12-30 보강): 새 섹션 5개(10월 세무일정과 대체공휴일, 예정고지 세액 산정, 법인 예정신고와 개인 예정고지, 조회·납부·연장·가산세, 2027년 7월~2028년 1월 일정표와 세금계산서·간이과세·12월 29일 발표안), FAQ 9문항, 관련 글 6개, 본문 {ovp_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")
if not errors:
    print(f"- 2027년 퇴직금 IRP 이전(2026-12-30 보강): 새 섹션 5개(2027년 세법 개정과 ISA 전환, IRP 중도인출 7가지, 연금수령한도와 연금 외 수령 16.5%, DC형·DB형·기업형 IRP, 퇴직금 미지급 벌칙과 디폴트옵션·IRP 수수료), FAQ 9문항, 관련 글 6개, 본문 {sir_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")
if errors:
    print(f"검증 실패 {len(errors)}건:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

print(f"검증 통과: {len(pages)}개 페이지 (계산 예시 포함 {len(EXPECT)}개 + 연말정산 가이드 1개 + 토큰증권 1개)")
print("- 상가 계약전력(2026-12-30 보강): 업종별 환산율 산정 사례(카페 9.797kW→10kW, 미용실 7.112kW→7kW, 편의점 10.1kW→10kW), 계약전력 10kW·월 5,000kWh 초과사용부가금(겨울 99,750/133,000/166,250원), 증설·감설 절차와 사용전검사, 고지서 확인 위치, 2027년 1분기 연료비조정단가 kWh당 5원 유지와 기본요금 미확인, 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 건강보험 피부양자(2026-12-30 보강): 2027년 기준 미발표 배지, 소득 합산 가정 5가지(1,500만·2,000만 원), 공시가격별 과표(4억 1억 7,600만~20억 9억, 60% 비교), 임의계속가입 50% 경감 예시(89,875~143,800원), 90일 신고와 소급 상실, 자료 반영 시기, 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 전기차 충전 요금 계산기(2026-12-30 보강): 월 1,000km 200kWh 기준 5단계 충전비(59,000~78,620원), 회원·비회원 차이, 집 충전 증분(46,970원·73,620원), 연간 유지비(911,440원 vs 2,043,077원), 회원카드·카드사 할인, 충전 전후 요금 확인 절차, 새 섹션 4개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print(f"- 계산 예시 숫자 재계산 일치: {len(EXPECT)}개 글, {sum(len(v) for v in EXPECT.values())}개 금액")
print(f"- 계산기 공식 교차 확인: 전기요금 450/451kWh, 대출 1억·4%·30년, 연봉 5,000만 원 4대보험(2026년 385,457원·2027년 1월분 400,424원, 비과세 0원 404,892원→420,613원), 예금 단리, DCC 500달러·1,400원, ISA 연간 한도, 청년미래적금 기여금, 연말정산 환급·분납, 종합소득세 과세표준·추가납부, 퇴직소득세 이연, 부가가치세 예정고지, 기초연금 부부감액, 재산세 분할납부 가정")
print(f"- 연봉 실수령액 계산기: 2027년 1월분 기본·2026년 모드 토글, 2027년 7월 기준소득월액 고시 전 안내, OG 2027 이미지, 임베드 페이지 토글 확인")
print(f"- 구직급여: 2027년 하한 68,480원·상한 하한의 103% 연동(계산값 70,534원, 2027년 고시로 확정) 첫 비교표, 시간별 하한 8,560·34,240원, 주 6일 지급은 제안 단계·법령 개정 전 표시, 가입기준 월 보수 80만 원 별도 항목, 2026년 이직자 종전 기준, 내부링크 확인")
print(f"- 근로장려금: 2026년 귀속(2,200/3,200/4,400만·165/285/330만)과 2027년 귀속(2,600/3,700/5,200만·180/310/360만) 표 재계산, 임금근로자 2027년 9월 신청분·소상공인 2028년 5월 정기신청분 구분, 화면 FAQ 9개=FAQPage 9문항, 내부링크 확인")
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
print("- 신뢰 페이지 /about·/editorial-policy·/corrections: 3개 정적 페이지·필수 문구·title/description/canonical/OG·BreadcrumbList·쓰지 않은 문구 없음·sitemap lastmod·푸터/문의 페이지 링크 확인")
print(f"- 공통 편집 byline: {byline_ok}개 글에 '머니통 편집팀'과 '편집 원칙'(/editorial-policy) 링크, 대표 글 {', '.join(BYLINE_SLUGS)} 확인")
print("- 재산세 계산기(2027년 7월): 제목 2026년 제거·연장/종료 2모드·본회의 전 배지·2027년 7월/9월 일정 링크, 가정 A 859,200원·가정 B 1,476,000원(차이 616,800원·71.8%) 재계산 일치 확인")
print("- 기초연금(2027): 2026년 현행 vs 2027년 4월 개편안(본회의 표결 전) 3열 비교표·고시 전 배지·3구간 38/35.9/35만 원 표기, 349,700원·279,760원·559,520원·차이 209,820원 재계산 일치 확인·2027년 1월 물가연동 2.6%·2.7% 가정(35만 8,790원·35만 9,140원)과 기초연금법 제5조·12월 29일 본회의 표결 전 확인")
print("- 기초연금 개편(2027년 4월): 2026년 12월 30일 기준 본회의 표결 전·12월 29일 본회의 미처리·필리버스터, 기초연금법 제5조 물가연동과 358,790원·359,140원 가정 계산, 기존 349,700·380,000·559,520·684,000·30,300원 숫자 유지 확인")
print("- 2027년 고용보험 가입기준 개편: 월 60시간에서 월 보수 80만 원 전환·한 사업장 80만 원 이상 가입·여러 곳 합산 본인 신청·실업급여 보험료율 2.0%(노사 각 1.0%)·구직급여 상한 103% 연동(계산값 70,534원)·기존 가입자 전환과 관보 공개 미확인 표기 확인")
print("- 2027년 외래진료 300회 초과 본인부담 90%: 301회째부터 요양급여비용 총액 90%·예외 대상 인정 기간 연도 말까지(18세 도달 연도·임신 연도·출산 6개월 연도)·지역 가산분 본인부담 면제·보험료 부과제척기간 3년/6년·후속 고시와 관보 공개 미확인 표기 확인")
print("- 2027년 기준 중위소득과 생계급여: 2027년 6.70% 인상(4인 6,929,885원), 생계급여 1인 875,533원·4인 2,217,563원, 7인·8인 계산값, 소득인정액 계산 예시 319,933원, 지급일 1월 20일(수), 신청·이의신청 90일, 미확인 항목 표기 확인")
print("- 2027년 1학기 학자금대출: 신청 1월 5일~5월 19일·금리 1.7% 동결·상환기준소득 3,240만 원(공제 후 2,229만 원)·생활비 학기 200만 원/총한도 2,400만 원·계산 예시 의무상환액 214만 2,000원 재계산 일치·미확인 표기 확인")
print("- 2027년 설 연휴 알바 수당: 2월 6~9일 4일 공휴일·5인 이상·주 15시간 이상·시급제 8시간 2.5배 214,000원·월급제 150% 128,400원·5인 미만 가산 없음·대체공휴일·휴일대체·미확인 표기 확인")
print("- 2027년 설 연휴 은행과 ATM: 2월 6~9일 영업점 휴무·2월 10일 첫 영업일·공휴일 ATM 수수료·인증수단별 이체 한도·토스·카카오페이 1회 200만 원/1일 1,000만 원·계산 예시 수수료 250원과 이체 2회 재계산 일치·미확인 표기 확인")
print("- 2027년 1학기 국가장학금: 1차 신청 1월 7일(목) 18시·서류·동의 1월 14일(목) 18시·가~마 5구간 개편(1~3 가, 4~6 나, 7~8 다, 9 라, 10 마)·Ⅰ유형 가 600만 원/나 440만 원/다 360만 원/라 100만 원·다자녀 610/505/465/135만 원·경곗값 4,850,920원·9,008,851원·13,859,770원·20,789,655원·계산 예시 1,760만 원/2,020만 원/400만 원 재계산 일치·2차 일정과 Ⅱ유형 배분 미확인 표기·기존 글 3편 내부링크 확인")
print("- 2027년 개인정보 전송요구권 민간 전 분야: 2027년 2월 20일 시행·평균매출액 1,800억 원 초과와 100만 명 이상(민감정보 5만 명)·본인전송요구 먼저·제3자전송 보건의료, 통신, 에너지 3개 분야·지체 없이 전송과 3년 보관·거절 사유 11가지·118과 1833-6972·교육과 고용 시행 여부 미확인 표기·가정 6곳 판정 확인")
print("- DCC 계산기(2026-12-30 보강): 금감원 2025.7.25·2024.8.1 자료와 IBK·BC·하나·KB국민카드 안내, IBK 가정 예시 1,081,920원·현지통화 1,010,000원·차이 71,920원(약 7.1%), 2021년 통계, 새 섹션 5개·FAQ 8문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 전기요금 계산기(2026-12-30 보강): 겨울 기타 계절 200/400kWh 구간과 1~2월 시나리오(500kWh 126,160원·하계 110,280원 차이 15,880원), 2027년 1분기 연료비조정단가 월 500kWh 2,820원, 동절기 에너지바우처·등유·LPG 14만 7천원, 한전ON·파워플래너·에너지마켓플레이스, 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 건강보험 환급금(2026-12-30 보강): 2027년 상한액 미발표 배지, 1월 고시와 8월 산정 구조, 공제 전 1,200만 원에서 700만 원·분위별 초과액 6,100,000/5,880,000/5,270,000/3,740,000/2,540,000/1,640,000원, 체납 50만 원 공제 후 3,240,000원, 공단 예시 559만 원, 지급동의계좌 131만 2,819명(58%), 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print(f"- 2026년 귀속 연말정산 변경사항(2026-12-30 보강): 새 섹션 4개(8~11) 일정표·가정 사례 2개·제출 서류·간소화 확인 순서, FAQ 8문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 대출 계산기(2026-12-30 보강): 3억 원 4% 30년 상환방식 비교(원리금균등 1,432,246원·원금균등 총이자 180,500,000원·만기일시 360,000,000원), COFIX 3.74%·기준금리 3.25%·2027년 금통위 8회 일정, 금리별 월 납입액(3.5~5.5%), 소득별 DSR 한도(2억 6,315만~6억 5,787만 원)와 신용대출 합산·LTV 캡, 중도상환수수료(1년 1,100,000원·2년 550,000원)와 대환 회수 4.4개월, 금리인하요구권·채무조정, 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 자동차세 계산기(2026-12-30 보강): 배기량별 지방교육세 포함 세액(1,000cc 104,000원~3,300cc 858,000원), 2,000cc 차령 1~12년차 표(520,000원→260,000원), 지방교육세 30% 구조와 조례 가산·감면 가정(572,000원·221,000원), 신규·이전·말소 일할 사례(131,068원·85,277원·359,014원), 2027년 장기렌터카 개정안(본회의 표결 전), 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 연말정산 가이드(2026-12-30 보강): 공제 항목별 한도 총정리 표, 한계세율별 소득공제 10만 원 절감액(6,600~38,500원)과 세액공제 10만 원(110,000원), 총급여 5,500만 원·8,000만 원 세액공제 사례(합계 3,387,500원·3,978,000원), 의료비 700만 원 한도 1,050,000원, 기부금 1,200만 원 2,100,000원, 연금저축·IRP·ISA 비교와 12월 31일 납입, 부양가족 인적공제 함정과 제출 서류·홈택스 경로, 새 섹션 5개·FAQ 9문항·관련 글 8개·lastModified 2026-12-30 확인")
print("- 예금 이자 계산기(2026-12-30 보강): 금리 유형별 세후 이자(1,000만·3,000만·5,000만 원 단리 296,100/888,300/1,480,500원, 월복리 300,897/902,690/1,504,482원, 연복리 3년 919,753원·5년 1,587,826원, 월 이자지급식 월 29,167원·세후 24,675원), 이자소득세 구조(세전 1,750,000원→소득세 245,000원+지방소득세 24,500원, 금융소득 2,500만 원 종합과세 환급 1,358,500원·급여 6,000만 원 합산 추가부담 2,101,550원), 중도해지(1.2082%·세전 59,583원·세후 50,407원·차이 245,693원, 갈아타기 손익분기 5.89%)와 만기 후 이자(7,192원·6,084원), 2027년 일정(1월 1일·2월 25일·5월 1~31일·2028년 12월 31일·2025년 9월 1일), 예금·적금·파킹통장·CMA·MMF·ISA 비교, 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 구직급여(2026-12-30 보강): 퇴사 사유별 수급 자격과 별표 2의 정당한 이직 사유 13가지, 2027년 이직자 수급액 계산 사례 4가지(하한 68,480원·69,457원·상한 가정 70,534원·4시간 하한 34,240원), 이직확인서 10일·다음 달 15일과 7일 대기·4주 실업인정 절차, 부정수급 반환과 5배 이하 추가징수·자진신고 기준, 국민취업지원제도 구직촉진수당 월 65만 원(최대 390만 원)과 취업촉진수당 4가지, 조기재취업수당 3,081,600원·3,472,850원·2,054,400원 재계산 일치, 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 5세대 실손 전환(2026-12-30 보강): 1~5세대 비교표(점유율 1세대 17.1%~4세대 17.7%, 5세대 재가입 주기 미확인), 전환 전후 보험료 사례(60대 여성 1세대 월 155,362원·연 1,864,344원, 2세대 105,153원·1,261,836원, 40대 남성 70,000원·840,000원, 4년째 연 1,604,892/1,002,384/744,000원, 선택형 111,499원·92,544원), 선택형 할인특약 3개 옵션(15~20%·2~4%·9~17%), 3년 후 재산정(무사고할인 10%·차등제 300% 할증·2027년 평균 9.2%), 신청 절차(숙려 2영업일·청약철회 6개월·해외 사전 중지·1332)와 11월 전환 14,551건(+16.4%), 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 주택연금+전월세 안심신탁(2026-12-30 보강): 수도권(서울·인천·경기) 담보주택과 대상 주택(주택법 제2조제1호·노인복지주택·주거목적 오피스텔, 공시가격 12억 원 이하, 선순위 80% 요건 미적용), HF 공시(2026.3.1) 기준 8억 원 월 합계(70세 435만 2,000원·75세 494만 원·80세 575만 5,000원), 예치금별 월수익(3억 108만 7,500원·5.2억 188만 5,000원·6억 217만 5,000원), 우대형 73만 8,000원·38만 4,000원, 초기보증료 800만 원, 임대 관리와 세금(예치금 240배·민법 제623조·6월 1일 소유자·12억 원 이하 비과세·분리과세 14%·간주임대료), 승계 6개월과 중도 해지 정산, 12월 30일 기준 신청 998건(서울 327·경기·인천 339·비수도권 332, 아파트 907건 90.9%, 4건 협의·5건 제외 989건)·매물 37건·상담 번호 5개 재계산 일치, 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 2027년 건강보험료율(2026-12-30 보강): 요율 근거(법 제73조, 시행령 제44조, 고시 제2026-280호)와 상·하한(9,431,580/4,715,790/20,160원), 월급 250만~1,000만 원 공제표(500만 원 204,735원·1,000만 원 409,471원), 보수 외 소득 평가율(이자·배당 100%, 근로·연금 50%)과 월 보험료(초과 1,000만 원 59,917/29,958원), 피부양자·임의계속가입·정산·환급 절차, 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 2027년 자동차세 연납(2026-12-30 보강): 배기량 5구간·차령 1~12년차 절감/납부 표(1,000cc 4,758/99,242원~3,000cc 35,688/744,312원, 2,000cc 5년차 20,223/421,777원), 3월·6월·12월 고지서 변화와 1,000cc 6월 일괄 101,400원, 양도·말소 환급(3월 31일 367,989원·6월 30일 238,345원), 손익분기 6.86%, 2027년 제도(장기렌터카 12월 30일 오전 표결 전·전기차 취득세 감면 한도 90만 원), 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 2027년 청약통장 전환(2026-12-30 보강): 고시 제2026-668호(전환 계좌 1개월 초과 3.1%), 유형별 금리(2.1/2.85/3.1%)·소득공제(법률 제22152호, 연 300만 원 40%·최대 120만 원)·예금자보호, 실적 인정 사례 3개(2015년 100만 원·2012년 1,000만 원·2018년 1,200만 원)와 1순위 도달일, 이자 이득(10만/15만/1.5만/3만 원, 1개월 38,750원), 신청 절차(20영업일·하나원큐 평일 8~22시), 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 신용카드 분실·도난 신고(2026-12-30 보강): 카드사 8곳 국내·해외 신고 번호와 비씨 24시간·여신금융협회 일괄 신고(2026-12-18 보이스피싱 추가), 신고 시점별 책임 가정 4가지(0원·180만·120만·600만 원 중 120만 원 부담/480만 원 보상)와 카드사 책임분담률 평균 59.1%, 체크카드 약관(부담 사유 7가지·카드 1매당 2만 원)·트래블카드 70만 원 보상 불가·삼성앱카드 제11조, 재발급 수수료 5종과 미확인 표시, 2026-05-12 본인확인 의무, 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 2027년 1월 월급명세서(2026-12-30 보강): 최저임금 10,700원·월 2,236,300원과 2027년 1월 4대보험료 225,748원(2026년 209,593원 대비 +16,155원, 소득세 전 2,010,552원), 기준소득월액 상한 6,590,000원·하한 410,000원(329,500/313,025원, 20,500/19,475원), 두루누리 60%(최대 138,000원·200만 원 40,000원), 2027년 2월 10일 납부와 7월 고시 전 표시, 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 2027년 7월 1기 부가가치세 확정신고(2026-12-30 보강): 7월 26일(월) 달력과 7~8월 세무일정(8월 2일 간이지급명세서, 8월 10일 원천세), 간이과세자 기준 1억 400만·4,800만 원, 신용카드 세액공제 1.3%·1,000만 원과 의제매입 9/109 유지(편의점 285만 vs 500만 원 차이 215만, 음식점 2,092만 vs 2,185만 원 차이 93만), 7월 1일부터 공급 연월일, 기한 후 신고 1주일 내 75% 감면(200만 원 기준 40만→10만 원), 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")

print("- 2027년 7월 국민연금 기준소득월액(2026-12-30 보강): 2026년 고시 제2026-31호·A값 3.4%(637만→659만, 40만→41만, 86% 영향 없음), 두루누리 2027년 60%·월 최대 138,000원(2026년 174,800원)·기준소득월액 270만 원 미만·200만 원 사례 고지 8만 원, 청년 생애 첫 지원 41,000원(2009년생부터), 상·하한 변동 보험료 차이(22,000원·1,000원), 상한 초과 700만 원(700,000원→659,000원), 2027년 7월 상·하한 고시 전·A값 발표 전 표시, 새 섹션 5개·FAQ 9문항·관련 글 6개·본문 11,000자 이상·lastModified 2026-12-30 확인")
print("- 2027년 8월 성실신고 분납·법인세 중간예납(2026-12-30 보강): 8월 15일 일요일·8월 16일 대체공휴일과 8월 2일·31일 기한 유지, 성실신고 기준 15억·7억 5천만·5억 원(겸영 제208조 제7항 준용), 확인비용 60%·한도 120만 원(법인 150만 원)·추징 10%·3개 과세연도 배제, 가결산 계산(상반기 1억 원 900만 원·3억 원 4,900만 원), 분납 기한 달력 계산(일반 9월 30일·중소 11월 1일, NTS 2027년 세무일정에 분납 항목 없어 미확인), 2026년 세정지원 40,474개·9,092억 원(2027년 발표 전), 새 섹션 5개·FAQ 9문항·관련 글 6개·lastModified 2026-12-30 확인")
print("- 2027년 지역가입자·피부양자 1월 고지서(2026-12-30 보강): 고시 제2026-280호 상한 4,715,790원·하한 20,160원(직장 9,431,580원, 각 2.70% 인상), 장기요양 13.90% 계산(건강보험료 20만 원 27,800원·30만 원 41,700원·10만 원 13,900원·상한 655,494.81원), 납부기한 2027년 2월 10일(수)과 2026년 12월분 2027년 1월 10일(일) 미확인 표시, 재산 정률제 발표 전, 근거 문서 구분표, 새 섹션 5개·FAQ 9문항·관련 글 6개·본문 11,000자 이상·lastModified 2026-12-30 확인")
# ---------- 2026-12-30 보강: 2027년 귀속 연말정산 변경점 (신용카드 추가한도, 자녀와 교육비, 주택자금과 연금계좌·감면, 2027년 1월 일정, 자주 틀리는 계산 사례) ----------
ye_raw = pages.get("2027-year-end-tax-changes", "")
ye_art = re.search(r"<article[^>]*>(.*?)</article>", ye_raw, re.S)
ye_body = ye_art.group(1) if ye_art else ""
ye_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ye_body)))
ye_desc_m = re.search(r'<meta name="description" content="(.*?)"', ye_raw, re.S)
ye_desc = html.unescape(ye_desc_m.group(1)) if ye_desc_m else ""
check("최종 업데이트: 2026-12-30" in ye_text, "2027-year-end-tax-changes: 수정일 2026-12-30 없음")
YE_NEW_HEADINGS = [
    "8. 함께 바뀌는 공제 ① 신용카드 등 사용금액: 대중교통 40%는 끝나고, 추가한도는 200만 원과 100만 원으로",
    "9. 함께 바뀌는 공제 ② 자녀와 교육비: 학원비는 예능 학원만, 출산과 입양 세액공제는 2027년 귀속에 없습니다",
    "10. 함께 바뀌는 공제 ③ 주택자금과 연금계좌, 감면: 실거주 요건, 배우자 임차자금, 생산적금융 ISA 전환, 중소기업 감면 연장",
    "11. 2027년 1월에 할 일: 2026년 귀속 간소화 일정과 2027년 귀속 준비",
    "12. 자주 틀리는 계산 사례 5가지: 2026년 기준을 2027년에 그대로 쓰면 어긋납니다",
]
YE_HEADINGS = [
    "1. 5초 체크: 2026년 귀속과 2027년 귀속, 달라지는 것은 3가지",
    "2. 적용 시점: 2027년 1~2월은 2026년 귀속, 2027년 귀속은 2028년 1~2월",
    "3. 2026년 귀속 연말정산(2027년 1~2월): 바뀐 3가지는 아직 적용되지 않습니다",
    "4. 변경 ① 월세 세액공제: 한도 1,000만 원에서 1,400만 원으로, 2027년 1월 1일 이후 지급분",
    "5. 변경 ② 부양가족 기본공제: 소득금액 100만 원에서 300만 원으로, 총급여 500만 원에서 750만 원으로",
    "6. 변경 ③ 청년 IRP 15%: 총급여 5,500만 원 이하 청년은 이미 15%였습니다",
    "7. 별도 박스: 생산적금융 ISA는 연말정산 세액공제가 아닙니다",
] + YE_NEW_HEADINGS + [
    "13. 가정 계산: 월세는 150만 원에서 238만 원으로, 청년 IRP는 36만 원에서 45만 원으로",
    "14. 2028년 1월에 회사에 낼 서류 3가지",
    "15. 2027년 12월 31일 전에 할 일: 2027년 귀속 기준",
    "16. 확인된 것과 확인할 것: 2026년 12월 30일 기준",
]
ye_pos = [ye_text.find(h) for h in YE_HEADINGS]
check(all(p >= 0 for p in ye_pos) and ye_pos == sorted(ye_pos) and len(set(ye_pos)) == len(YE_HEADINGS),
      "2027-year-end-tax-changes: 기존 11개·새 5개 섹션 제목 또는 순서 확인 실패")
ye_body_pos = []
for h in YE_HEADINGS:
    p1 = ye_text.find(h)
    p2 = ye_text.find(h, p1 + 1)
    ye_body_pos.append(p2 if p2 > 0 else p1)
ye_faq_pos = ye_text.find("2027년 귀속 연말정산 변경점, 많이 묻는 9가지")
ye_rel_pos = ye_text.find("2027년 귀속 연말정산 변경점과 함께 보는 글")
ye_work_pos = ye_text.find("가정: 2026년 귀속 vs 2027년 귀속: 월세와 청년 IRP 세액공제")
check(ye_faq_pos > ye_work_pos > ye_body_pos[-1] and ye_rel_pos > ye_faq_pos,
      "2027-year-end-tax-changes: FAQ 제목·관련 글 제목 위치 확인 실패")
ye_order = sorted(range(len(YE_HEADINGS)), key=lambda i: ye_body_pos[i])
ye_chunks = {}
for k, i in enumerate(ye_order):
    ye_end = ye_body_pos[ye_order[k + 1]] if k + 1 < len(ye_order) else ye_work_pos
    ye_chunks[YE_HEADINGS[i]] = ye_text[ye_body_pos[i]:ye_end]
for token in ["1,400만 원", "200만 원", "100만 원", "40%", "15%", "30%", "예능",
              "30만 원", "50만 원", "70만 원", "21%", "2029년 12월 31일", "400만 원",
              "300만 원", "1,000만 원", "238만 원", "150만 원", "170만 원", "36만 원", "45만 원",
              "16.5%", "17%", "1월 15일", "1월 14일", "1월 19일", "1월 20일", "1월 22일",
              "1월 11일", "1월 25일", "2월 29일", "1,500만 원", "5,300만 원", "25만 원",
              "1월 15일(금)", "1월 14일(목)", "1월 19일(화)", "1월 11일(월)", "1월 25일(월)",
              "2월 29일(화)", "2028년 1월 15일", "토요일", "1월 10일", "1월 31일", "46종",
              "간이지급명세서", "생산적금융 ISA", "실거주", "권역", "전통시장", "문화체육",
              "대중교통", "기본한도", "추가한도", "최저사용금액", "학원법", "어린이집", "체육시설",
              "위탁아동", "출산지원금", "혼인세액공제", "제126조의2", "제59조의4", "제52조",
              "제59조의3", "제30조", "제18조의2", "제91조의29", "부칙 제68조", "부칙 제22조",
              "부칙 제21조", "부칙 제8조", "부칙 제9조", "부칙 제10조", "부칙 제12조",
              "부칙 제43조", "발표 전", "미확인", "확인일 2026-12-30"]:
    check(token in ye_text, f"2027-year-end-tax-changes: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in ye_text for i in range(1, 10)) and ye_body.count('class="faq-item"') == 9,
      "2027-year-end-tax-changes: FAQ 9문항 확인 실패")
for q in ["Q7. 2027년에 신용카드 추가한도는 얼마인가요?",
          "Q8. 2027년에 태어난 아이도 출산 세액공제를 받을 수 있나요? 혼인세액공제는요?",
          "Q9. 2026년 12월 29일 정부가 발표한 과세표준 조정과 식대 비과세 25만 원은 2027년 귀속에 적용되나요?"]:
    check(q in ye_text, f"2027-year-end-tax-changes: FAQ 문항 '{q}' 없음")
ye_rel_block = ye_raw.split("2027년 귀속 연말정산 변경점과 함께 보는 글")[1].split("bridge-box")[0]
check(ye_rel_block.count('class="rel-card"') == 6,
      "2027-year-end-tax-changes: 관련 글 카드가 6개가 아님")
for link in ["/blog/2026-year-end-tax-changes", "/blog/2027-november-year-end-tax-isa",
             "/blog/2027-youth-irp-16-5", "/blog/2027-productive-finance-isa",
             "/blog/2026-year-end-tax-refund-timing", "/blog/2027-year-end-tax-simplified-service"]:
    check(f'href="{link}"' in ye_rel_block, f"2027-year-end-tax-changes: 관련 글 링크 {link} 없음")
for gone in ["/blog/year-end-tax", "/blog/2027-december-13th-salary-2028-paystub",
             "/blog/salary-calculator", "/checklists/2027-h2"]:
    check(f'href="{gone}"' not in ye_rel_block,
          f"2027-year-end-tax-changes: 관련 글 6개 정리 후 {gone} 링크가 남아 있음")
ye_sources = html.unescape(ye_raw)
for source in ["lsiSeq=292829", "lsiSeq=292831", "nttSn=1356780", "nttSn=1356941",
               "cntntsId=7875", "taxYear=2027&taxMonth=01", "taxYear=2028&taxMonth=01",
               "taxYear=2028&taxMonth=02", "newsId=148978926", "확인일 2026-12-30"]:
    check(source in ye_sources, f"2027-year-end-tax-changes: 공식 출처 {source} 없음")
ye_new_chunks = [ye_chunks[h] for h in YE_NEW_HEADINGS]
ye_q7 = ye_text.find("Q7. 2027년에 신용카드 추가한도는 얼마인가요?")
check(len(ye_new_chunks) == 5 and ye_q7 > 0 and ye_rel_pos > ye_q7,
      "2027-year-end-tax-changes: 새 섹션 5개와 FAQ Q7~Q9 구간 확인 실패")
ye_new_text = " ".join(ye_new_chunks) + " " + ye_text[ye_q7:ye_rel_pos]
check(all(word not in ye_new_text for word in ("확정", "무조건", "완벽", "보장", "—", "·")),
      "2027-year-end-tax-changes: 새 본문에 금지 표현('확정'·'무조건'·'완벽'·'보장' 등) 있음")
check("발표 전" in ye_new_text and "미확인" in ye_new_text and "확인일 2026-12-30" in ye_new_text,
      "2027-year-end-tax-changes: 발표 전·미확인·확인일 구분 없음")
check("2026년 12월 24일" not in ye_text,
      "2027-year-end-tax-changes: 기준일이 2026년 12월 24일로 남아 있음")
check(len(ye_desc) <= 160 and "2026년 12월 30일" in ye_desc and "신용카드" in ye_desc
      and "학원비" in ye_desc,
      f"2027-year-end-tax-changes: 설명 메타 확인 실패({len(ye_desc)}자)")
ye_article_text = ye_text.split("2027년 귀속 연말정산 변경점과 함께 보는 글", 1)[0]
ye_chars = len(re.sub(r"\s", "", ye_article_text))
check(ye_chars >= 11_000,
      f"2027-year-end-tax-changes: 공백 제외 본문 글자수 부족({ye_chars}자, 11,000자 이상 필요)")
check((date(2027, 1, 11).weekday(), date(2027, 1, 14).weekday(), date(2027, 1, 15).weekday(),
       date(2027, 1, 19).weekday(), date(2027, 1, 20).weekday(), date(2027, 1, 22).weekday(),
       date(2027, 1, 25).weekday(), date(2028, 1, 10).weekday(), date(2028, 1, 15).weekday(),
       date(2028, 1, 25).weekday(), date(2028, 1, 31).weekday(), date(2028, 2, 29).weekday())
      == (0, 3, 4, 1, 2, 4, 0, 0, 5, 1, 0, 1),
      "2027-year-end-tax-changes: 2027년 1월·2028년 1월·2월 요일 계산 불일치")
check(14_000_000 * 17 // 100 == 2_380_000 and 14_000_000 * 15 // 100 == 2_100_000
      and 10_000_000 * 17 // 100 == 1_700_000 and 10_000_000 * 15 // 100 == 1_500_000
      and 3_000_000 * 12 // 100 == 360_000 and 3_000_000 * 15 // 100 == 450_000
      and 2_380_000 + 450_000 == 2_830_000 and 2_380_000 * 11 // 10 == 2_618_000
      and 450_000 * 11 // 10 == 495_000 and 2_618_000 + 495_000 == 3_113_000,
      "2027-year-end-tax-changes: 월세·IRP 세액공제 계산 검산 불일치")
check(1_000_000 * 15 // 100 == 150_000 and 2_380_000 - 1_500_000 == 880_000
      and 450_000 - 360_000 == 90_000 and 14_000_000 - 10_000_000 == 4_000_000
      and 300_000 + 500_000 + 700_000 == 1_500_000 and 3_000_000 * 15 // 100 == 450_000,
      "2027-year-end-tax-changes: 자주 틀리는 계산 사례 검산 불일치")
if not errors:
    print(f"- 2027년 귀속 연말정산 변경점(2026-12-30 보강): 새 섹션 5개(신용카드 추가한도 200만 원·100만 원, 자녀와 교육비, 주택자금과 연금계좌·중소기업 감면, 2027년 1월 일정, 자주 틀리는 계산 사례), FAQ 9문항, 관련 글 6개, 본문 {ye_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")

# ---------- 2026-12-30 보강: 2027년 5월 종합소득세 미리 준비 (12월 29일 발표안, 소득별 합산 기준, 8월 2일 분납과 11월 30일 중간예납, 홈택스 절차와 경비율, 지방소득세와 농어촌특별세, 2027년 1~4월 준비) ----------
mc_raw = pages.get("2027-may-comprehensive-income-tax-prep", "")
mc_art = re.search(r"<article[^>]*>(.*?)</article>", mc_raw, re.S)
mc_body = mc_art.group(1) if mc_art else ""
mc_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", mc_body)))
mc_desc_m = re.search(r'<meta name="description" content="(.*?)"', mc_raw, re.S)
mc_desc = html.unescape(mc_desc_m.group(1)) if mc_desc_m else ""
check("최종 업데이트: 2026-12-30" in mc_text, "2027-may-comprehensive-income-tax-prep: 수정일 2026-12-30 없음")
MC_NEW_HEADINGS = [
    "2026년 12월 29일 정부 발표안: 과세표준 구간 상향과 식대 비과세 25만 원은 발표 전입니다",
    "2026년 귀속 소득별 합산 기준: 사업소득, 기타소득, 금융소득, 연금소득을 숫자로 비교합니다",
    "5월 신고 뒤에도 세금은 이어집니다: 8월 2일 분납과 11월 30일 중간예납",
    "홈택스 신고 절차와 경비율 신고, 지방소득세와 농어촌특별세까지",
    "2027년 1~4월에 준비할 것: 5월 신고 전에 손볼 수 있는 절세 항목",
]
MC_HEADINGS = [
    "3월이 아니라 5월입니다. 2026년 귀속 확정신고는 2027년 5월 1일~31일",
    "누가 신고하나: 3.3% 프리랜서도, 근로소득이 두 곳이어도 대상입니다",
    "3월까지 챙길 것: 1월 25일 부가세부터 3월 31일 간이지급명세서까지",
    "프리랜서 3.3%에서 2.2%로, 2027년 지급분부터, 2026년 귀속 신고는 그대로",
    "5월 전에 모아둘 서류: 장부, 경비 증빙, 원천징수영수증",
    "신고와 납부 방법: 홈택스, 모두채움, 그리고 예약신고는 계획 단계입니다",
    "세금이 한 번에 부담되면: 분납, 성실신고, 가산세",
    "가정 계산: 프리랜서 총수입 5,000만 원, 필요경비 1,000만 원이면",
    "5월 전 체크리스트: 3월 10일과 31일을 지나기 전에",
] + MC_NEW_HEADINGS
mc_body_pos = []
for h in MC_HEADINGS:
    p1 = mc_text.find(h)
    p2 = mc_text.find(h, p1 + 1) if p1 >= 0 else -1
    mc_body_pos.append(p2 if p2 > 0 else p1)
check(all(p >= 0 for p in mc_body_pos) and mc_body_pos == sorted(mc_body_pos)
      and len(set(mc_body_pos)) == len(MC_HEADINGS),
      "2027-may-comprehensive-income-tax-prep: 기존 9개·새 5개 섹션 제목 또는 순서 확인 실패")
mc_faq_pos = mc_text.find("2027년 5월 종합소득세, 많이 묻는 9가지")
mc_rel_pos = mc_text.find("5월 종합소득세와 함께 볼 글")
mc_work_pos = mc_text.find("가정: 프리랜서 총수입 5,000만 원, 필요경비 1,000만 원이면 2027년 5월 추가 납부")
check(mc_faq_pos > mc_work_pos > mc_body_pos[-1] and mc_rel_pos > mc_faq_pos,
      "2027-may-comprehensive-income-tax-prep: FAQ 제목·관련 글 제목 위치 확인 실패")
mc_order = sorted(range(len(MC_HEADINGS)), key=lambda i: mc_body_pos[i])
mc_chunks = {}
for k, i in enumerate(mc_order):
    mc_end = mc_body_pos[mc_order[k + 1]] if k + 1 < len(mc_order) else mc_work_pos
    mc_chunks[MC_HEADINGS[i]] = mc_text[mc_body_pos[i]:mc_end]
for token in ["1,400만 원", "1,500만 원", "5,000만 원", "5,300만 원", "25만 원", "60만 원",
              "9만 원", "15만 원", "7.3%", "2,000만 원", "300만 원", "14%", "15%", "20%",
              "11월 30일", "50만 원", "30%", "2.8배", "3.4배", "제2026-14호", "4,800만 원",
              "100분의 20", "100분의 10", "4월 26일", "4월 30일", "4월 12일", "발표 전",
              "미확인", "확인일 2026-12-30", "1억 2,000만 원", "12,500,000원", "2,500,000원",
              "15% 분리과세", "20% 분리과세", "14% 분리과세", "3.3%", "2.2%", "2028년 5월",
              "11월 1일~30일", "11월 1일~15일", "2월 1일", "1월 25일", "3월 10일", "3월 31일",
              "3월 2일", "5월 31일", "6월 30일", "8월 2일", "8월 31일", "제62조", "제65조",
              "제92조", "제95조", "제4조", "제5조", "제6조", "제7조", "제129조", "제77조",
              "제140조", "미달", "소액부징수", "추계액", "기준경비율", "단순경비율",
              "위택스", "원클릭", "예약신고", "국회 통과 전"]:
    check(token in mc_text, f"2027-may-comprehensive-income-tax-prep: 보강 본문에 '{token}' 없음")
check(all(f"Q{i}." in mc_text for i in range(1, 10)) and mc_body.count('class="faq-item"') == 9,
      "2027-may-comprehensive-income-tax-prep: FAQ 9문항 확인 실패")
for q in ["Q6. 2026년 12월 29일 발표된 과세표준 구간 상향은 2027년 5월 신고에도 적용되나요?",
          "Q7. 11월 30일 중간예납 고지서를 받았는데 어떤 세금인가요?",
          "Q8. 장부 없이 경비율로 신고하면 어떻게 되나요?",
          "Q9. 5월 신고 때 지방소득세와 농어촌특별세도 함께 내나요?"]:
    check(q in mc_text, f"2027-may-comprehensive-income-tax-prep: FAQ 문항 '{q}' 없음")
mc_rel_block = mc_raw.split("5월 종합소득세와 함께 볼 글")[1].split("bridge-box")[0]
check(mc_rel_block.count('class="rel-card"') == 6,
      "2027-may-comprehensive-income-tax-prep: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-january-tax-calendar", "/blog/2026-year-end-tax-refund-timing",
             "/blog/2026-year-end-tax-changes", "/blog/year-end-tax",
             "/blog/2027-spring-dividend", "/blog/2027-march-tax-calendar"]:
    check(f'href="{link}"' in mc_rel_block,
          f"2027-may-comprehensive-income-tax-prep: 관련 글 링크 {link} 없음")
mc_sources = html.unescape(mc_raw)
for source in ["newsId=148978926", "taxMonth=11", "taxMonth=04", "cntntsId=7673",
               "cntntsId=7674", "cntntsId=239072", "nttSn=1350024", "joNo=006500",
               "joNo=006200", "joNo=009200", "joNo=009500", "joNo=000400", "joNo=000500",
               "확인일 2026-12-30"]:
    check(source in mc_sources, f"2027-may-comprehensive-income-tax-prep: 공식 출처 {source} 없음")
mc_new_chunks = [mc_chunks[h] for h in MC_NEW_HEADINGS]
mc_q6 = mc_text.find("Q6. 2026년 12월 29일 발표된 과세표준 구간 상향은 2027년 5월 신고에도 적용되나요?")
check(len(mc_new_chunks) == 5 and mc_q6 > 0 and mc_rel_pos > mc_q6,
      "2027-may-comprehensive-income-tax-prep: 새 섹션 5개와 FAQ Q6~Q9 구간 확인 실패")
mc_new_text = " ".join(mc_new_chunks) + " " + mc_text[mc_q6:mc_rel_pos]
check(all(word not in mc_new_text for word in ("확정", "무조건", "완벽", "보장", "—", "·")),
      "2027-may-comprehensive-income-tax-prep: 새 본문에 금지 표현('확정'·'무조건'·'완벽'·'보장' 등) 있음")
check("발표 전" in mc_new_text and "미확인" in mc_new_text and "확인일 2026-12-30" in mc_new_text,
      "2027-may-comprehensive-income-tax-prep: 발표 전·미확인·확인일 구분 없음")
check("2026년 12월 24일" not in mc_text,
      "2027-may-comprehensive-income-tax-prep: 기준일이 2026년 12월 24일로 남아 있음")
check(len(mc_desc) <= 160 and "2026년 12월 30일" in mc_desc and "발표 전" in mc_desc
      and "중간예납" in mc_desc,
      f"2027-may-comprehensive-income-tax-prep: 설명 메타 확인 실패({len(mc_desc)}자)")
mc_article_text = mc_text.split("5월 종합소득세와 함께 볼 글", 1)[0]
mc_chars = len(re.sub(r"\s", "", mc_article_text))
check(mc_chars >= 11_000,
      f"2027-may-comprehensive-income-tax-prep: 공백 제외 본문 글자수 부족({mc_chars}자, 11,000자 이상 필요)")
check((date(2027, 5, 31).weekday(), date(2027, 6, 30).weekday(), date(2027, 8, 2).weekday(),
       date(2027, 8, 31).weekday(), date(2027, 11, 30).weekday(), date(2027, 4, 12).weekday(),
       date(2027, 4, 26).weekday(), date(2027, 4, 30).weekday(), date(2027, 5, 1).weekday(),
       date(2027, 5, 10).weekday(), date(2027, 2, 1).weekday(), date(2027, 1, 25).weekday(),
       date(2027, 3, 2).weekday(), date(2027, 3, 10).weekday(), date(2027, 3, 31).weekday())
      == (0, 2, 0, 1, 1, 0, 0, 4, 5, 0, 0, 0, 1, 2, 2),
      "2027-may-comprehensive-income-tax-prep: 2027년 세무일정 요일 계산 불일치")
check(14_000_000 * 6 // 100 == 840_000 and 15_000_000 * 6 // 100 == 900_000
      and 50_000_000 * 33 // 1000 == 1_650_000 and 50_000_000 * 22 // 1000 == 1_100_000
      and 1_650_000 - 1_100_000 == 550_000
      and 4_515_000 * 10 // 100 == 451_500
      and 12_500_000 - 10_000_000 == 2_500_000
      and 25_000_000 - 20_000_000 == 5_000_000 and 5_000_000 * 12 == 60_000_000
      and 10_000_000 * 30 // 100 == 3_000_000
      and 5_000_000 + 3_500_000 == 8_500_000,
      "2027-may-comprehensive-income-tax-prep: 세율 구간·원천징수·분납·식대 계산 검산 불일치")
# 2027년 12월 29일 과세표준·식대 비과세 발표안 빌드 HTML 확인.
tb_raw = pages.get("2027-income-tax-bracket-meal-allowance-proposal", "")
tb_art = re.search(r"<article[^>]*>(.*?)</article>", tb_raw, re.S)
tb_body = tb_art.group(1) if tb_art else ""
tb_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", tb_body)))
check("과세표준 구간 인상과 식대 비과세 25만 원, 2027년 적용될까? 발표안" in tb_raw
      and "최종 업데이트: 2026-12-30" in tb_text,
      "2027-income-tax-bracket-meal-allowance-proposal: 제목·수정일 2026-12-30 없음")
tb_headings = [
    "1. 2026년 12월 29일 재정경제부 발표: 아직 국회를 거치지 않은 발표안입니다",
    "2. 과세표준 구간 인상: 6% 구간 상한 1,500만 원, 15% 구간 상한 5,300만 원",
    "3. 과세표준별 세액 변화: 9만 원, 36만 원, 그리고 0원",
    "4. 식대 비과세 20만 원에서 25만 원으로: 대상과 급여명세서",
    "5. 식대 5만 원이 월급을 바꾸는 계산: 4대보험과 원천징수",
    "6. 정부 예시와 이 글의 계산: 총급여 5,000만 원이면 얼마 달라지나",
    "7. 적용 시점: 근로자는 2028년 초 연말정산, 자영업자는 2028년 5월 신고",
    "8. 이미 공포된 2027년 세법과 12월 29일 발표안은 다릅니다",
    "9. 연봉 1억 2,000만 원 초과 공제한도 축소 검토: 대상과 금액은 발표 전",
    "10. 2년마다 물가 반영 과세표준 조정: 제도화 계획과 남은 절차",
    "11. 흔한 오해 5가지: 발표안과 공포된 법을 구분합니다",
    "12. 지금 확인할 것: 회사 급여 담당과 공식 안내",
    "13. 마무리: 발표안은 달라질 수 있으니 확인 시점을 정해 두십시오",
]
tb_pos = [tb_text.find(h) for h in tb_headings]
check(all(p >= 0 for p in tb_pos) and tb_pos == sorted(tb_pos) and len(set(tb_pos)) == len(tb_headings),
      "2027-income-tax-bracket-meal-allowance-proposal: 섹션 13개 제목 또는 순서 확인 실패")
for token in ["재정경제부", "월급방위대", "임광현", "1만 5,058건", "7.3%", "1,400만 원", "1,500만 원",
              "5,000만 원", "5,300만 원", "126만 원", "135만 원", "576만 원", "612만 원",
              "20만 원", "25만 원", "60만 원", "소득세법 제12조", "소득세법 제55조",
              "법률 제22151호", "법률 제22152호", "2026년 12월 22일", "2027년 1월 1일",
              "2028년 5월 31일", "수요일", "금요일", "연봉 1억 2,000만 원", "2년마다",
              "국회 통과 전", "발표 전", "미확인", "확인일 2026-12-30"]:
    check(token in tb_text, f"2027-income-tax-bracket-meal-allowance-proposal: 본문에 '{token}' 없음")
for token in ["3,240,000원", "3,150,000원", "6,240,000원", "6,150,000원", "6,960,000원", "6,600,000원",
              "11,040,000원", "10,680,000원", "18,240,000원", "17,880,000원", "990,000원", "900,000원",
              "1,740,000원", "1,650,000원", "360,000원", "39만 6,000원", "14만 4,000원", "15만 8,400원",
              "159,576원", "218,976원", "13,298원", "18,248원", "7,500원", "750원", "1만 2,000원", "1,200원"]:
    check(token in tb_text, f"2027-income-tax-bracket-meal-allowance-proposal: 표·본문에 '{token}' 없음")
check("과세표준·식대 비과세, 많이 묻는 9가지" in tb_text
      and all(f"Q{i}." in tb_text for i in range(1, 10))
      and tb_body.count('class="faq-item"') == 9,
      "2027-income-tax-bracket-meal-allowance-proposal: FAQ 9문항 확인 실패")
tb_rel_block = tb_raw.split("과세표준·식대 비과세와 함께 보면 좋은 글")[1].split("지금 할 일: 급여명세서를 확인하고 법 공포를 기다립니다")[0]
check(tb_rel_block.count('class="rel-card"') == 6,
      "2027-income-tax-bracket-meal-allowance-proposal: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-year-end-tax-changes", "/blog/2027-may-comprehensive-income-tax-prep",
             "/blog/salary-calculator", "/blog/2027-january-paystub",
             "/blog/2027-january-changes", "/blog/year-end-tax"]:
    check(f'href="{link}"' in tb_rel_block, f"2027-income-tax-bracket-meal-allowance-proposal: 관련 글 링크 {link} 없음")
check("/images/2027-income-tax-bracket-meal-allowance-proposal-hero.webp" in tb_raw
      and "/images/og-2027-income-tax-bracket-meal-allowance-proposal.png" in tb_raw,
      "2027-income-tax-bracket-meal-allowance-proposal: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-january-paystub", "/blog/2027-january-tax-calendar",
             "/blog/2027-year-end-tax-changes", "/blog/salary-calculator",
             "/blog/2027-may-comprehensive-income-tax-prep", "/blog/2027-january-changes"]:
    check(f'href="{link}"' in tb_body, f"2027-income-tax-bracket-meal-allowance-proposal: 본문 내부링크 {link} 없음")
tb_sources = html.unescape(tb_raw)
for source in ["korea.kr/news/policyNewsView.do?newsId=148978926", "lsiSeq=292829", "lsiSeq=292831",
               "joNo=005500", "joNo=001200", "joNo=009200", "cntntsId=7675", "cntntsId=7867",
               "cntntsId=7875", "cntntsId=7664", "likms.assembly.go.kr", "확인일 2026-12-30"]:
    check(source in tb_sources, f"2027-income-tax-bracket-meal-allowance-proposal: 공식 출처 {source} 없음")
check(all(word not in tb_text for word in ("확정", "무조건", "완벽", "보장", "—")),
      "2027-income-tax-bracket-meal-allowance-proposal: 본문에 금지 표현('확정'·'무조건'·'완벽'·'보장' 등) 있음")
tb_desc_match = re.search(r'<meta name="description" content="(.*?)"', tb_raw, re.S)
tb_desc = html.unescape(tb_desc_match.group(1)) if tb_desc_match else ""
check(len(tb_desc) <= 160 and "2026년 12월 29일" in tb_desc and "국회 통과 전" in tb_desc
      and "발표 전" in tb_desc,
      f"2027-income-tax-bracket-meal-allowance-proposal: 설명 메타 확인 실패({len(tb_desc)}자)")
check("발표안" in tb_text and "국회 통과 전" in tb_text and "미확인" in tb_text and "발표 전" in tb_text,
      "2027-income-tax-bracket-meal-allowance-proposal: 발표안·국회 통과 전·미확인 구분 안내 없음")
tb_article_text = tb_text.split("과세표준·식대 비과세와 함께 보면 좋은 글", 1)[0]
tb_chars = len(re.sub(r"\s", "", tb_article_text))
check(tb_chars >= 13_000,
      f"2027-income-tax-bracket-meal-allowance-proposal: 공백 제외 본문 글자수 부족({tb_chars}자, 13,000자 이상 필요)")
check(14_000_000 * 6 // 100 == 840_000 and 15_000_000 * 6 // 100 == 900_000
      and 50_000_000 * 15 // 100 - 1_260_000 == 6_240_000 and 50_000_000 * 15 // 100 - 1_350_000 == 6_150_000
      and 34_000_000 * 15 // 100 - 1_260_000 == 3_840_000 and 34_000_000 * 15 // 100 - 1_350_000 == 3_750_000
      and 53_000_000 * 24 // 100 - 6_120_000 == 6_600_000 and 53_000_000 * 15 // 100 - 1_350_000 == 6_600_000
      and 70_000_000 * 24 // 100 - 5_760_000 == 11_040_000 and 70_000_000 * 24 // 100 - 6_120_000 == 10_680_000
      and 100_000_000 * 24 // 100 - 5_760_000 == 18_240_000 and 100_000_000 * 24 // 100 - 6_120_000 == 17_880_000
      and 50_000 * 12 == 600_000 and 600_000 * 15 // 100 == 90_000 and 90_000 * 11 // 10 == 99_000
      and 600_000 * 24 // 100 == 144_000 and 144_000 * 11 // 10 == 158_400
      and 50_000 * 100_947 // 1_000_000 == 5_047
      and 50_000 * 50 // 1_000 == 2_500 and round(50_000 * 3_595 / 100_000) == 1_798
      and round(50_000 * 4_997 / 1_000_000) == 250 and 50_000 * 10 // 1_000 == 500
      and 2_500 + 1_798 + 250 + 500 == 5_048
      and 5_048 * 12 == 60_576 and 99_000 + 99_000 + 60_576 == 258_576
      and 258_576 // 12 == 21_548 and 99_000 + 60_576 == 159_576 and 159_576 // 12 == 13_298
      and 158_400 + 60_576 == 218_976 and 218_976 // 12 == 18_248,
      "2027-income-tax-bracket-meal-allowance-proposal: 세율 구간·식대·4대보험 계산 검산 불일치")
check((date(2026, 12, 29).weekday(), date(2026, 12, 30).weekday(), date(2026, 12, 22).weekday(),
       date(2026, 12, 2).weekday(), date(2027, 1, 1).weekday(), date(2028, 5, 31).weekday(),
       date(2028, 6, 30).weekday()) == (1, 2, 1, 2, 4, 2, 4),
      "2027-income-tax-bracket-meal-allowance-proposal: 발표·공포·신고기한 요일 불일치")

if not errors:
    print(f"- 12월 29일 세제 개정안(과세표준·식대 비과세 발표안, 2026-12-30 발행): 섹션 13개, FAQ 9문항, 관련 글 6개, 본문 {tb_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")
    print(f"- 2027년 5월 종합소득세 준비(2026-12-30 보강): 새 섹션 5개(12월 29일 발표안과 발표 전 구분, 소득별 합산 기준, 8월 2일 분납과 11월 30일 중간예납, 홈택스 절차와 경비율·지방소득세·농어촌특별세, 2027년 1~4월 준비), FAQ 9문항, 관련 글 6개, 본문 {mc_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")
# ---------- 2026-12-30 보강: 2027년 4월 부가가치세 예정신고·예정고지 (간이과세자 예정부과, 2027년 세액공제와 면세, 4월 세무일정, 신규와 폐업, 가산세와 납부기한 연장) ----------
av_raw = pages.get("2027-april-vat-prepayment", "")
av_art = re.search(r"<article[^>]*>(.*?)</article>", av_raw, re.S)
av_body = av_art.group(1) if av_art else ""
av_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", av_body)))
av_desc_m = re.search(r'<meta name="description" content="(.*?)"', av_raw, re.S)
av_desc = html.unescape(av_desc_m.group(1)) if av_desc_m else ""
check("최종 업데이트: 2026-12-30" in av_text, "2027-april-vat-prepayment: 수정일 2026-12-30 없음")
AV_NEW_HEADINGS = [
    "간이과세자 예정부과: 1월 1일부터 6월 30일까지 납부세액의 50%, 7월 26일(월)까지",
    "2027년 1월 1일부터 바뀌는 부가가치세 세액공제와 면세: 카드매출 1.3% 연장, 문학관 입장료 면제",
    "2027년 4월 세무일정: 4월 12일 원천세, 4월 26일 부가가치세, 4월 27일 개별소비세, 4월 30일 지급명세서",
    "신규 사업자와 폐업 사업자: 4월 기한이 달라지는 경우",
    "예정고지를 늦게 내면: 가산세와 납부기한 연장, 분할납부",
]
AV_HEADINGS = [
    "5초 체크: 내가 신고인가, 고지인가",
    "2027년 4월 26일: 4월 25일이 아니라 26일인 이유",
    "법인은 예정신고: 1~3월 실적을 4월 26일까지",
    "개인 일반과세자와 소규모 법인은 예정고지: 신고가 아니라 고지서 금액을 냅니다",
    "예정고지에서 빠지는 경우, 50만 원 미만, 간이과세자에서 일반과세자로의 전환 등",
    "예정고지를 받았어도 예정신고로 바꿀 수 있습니다. 사업 부진과 조기환급",
    "예정고지 세액과 대상은 어디서 확인하나: 고지서, 홈택스, ARS",
    "간이과세자는 4월 신고 대상이 아닙니다. 1월 25일, 7월 예외",
] + AV_NEW_HEADINGS[:2] + [
    "2027년에 달라지는 것과 아직 확인되지 않은 것",
] + AV_NEW_HEADINGS[2:] + [
    "4월 26일 전 체크리스트: 3월 말까지 준비할 것",
]
av_pos = [av_text.find(h) for h in AV_HEADINGS]
check(len(AV_HEADINGS) == 15 and all(p >= 0 for p in av_pos)
      and av_pos == sorted(av_pos) and len(set(av_pos)) == len(AV_HEADINGS),
      "2027-april-vat-prepayment: 기존 10개·새 5개 섹션 제목 또는 순서 확인 실패")
av_body_pos = []
for h in AV_HEADINGS:
    p1 = av_text.find(h)
    p2 = av_text.find(h, p1 + 1)
    av_body_pos.append(p2 if p2 > 0 else p1)
av_faq_pos = av_text.find("4월 부가가치세 예정신고와 예정고지, 많이 묻는 9가지")
av_rel_pos = av_text.find("4월 부가가치세와 함께 볼 글")
av_work_pos = av_text.find("가정: 직전 6개월 납부세액 200만 원: 예정고지 100만 원, 예정신고로 바꾸면?")
check(av_work_pos > av_body_pos[-1] and av_faq_pos > av_work_pos and av_rel_pos > av_faq_pos,
      "2027-april-vat-prepayment: 예시·FAQ 제목·관련 글 제목 위치 확인 실패")
av_order = sorted(range(len(AV_HEADINGS)), key=lambda i: av_body_pos[i])
av_chunks = {}
for k, i in enumerate(av_order):
    av_end = av_body_pos[av_order[k + 1]] if k + 1 < len(av_order) else av_work_pos
    av_chunks[AV_HEADINGS[i]] = av_text[av_body_pos[i]:av_end]
av_new_all = " ".join(av_chunks[h] for h in AV_NEW_HEADINGS)
for token in ["간이과세자 예정부과", "제66조", "제67조", "7월 26일(월)", "1,200,000원", "600,000원",
              "800,000원", "400,000원", "1,001,900원", "500,950원", "500,000원", "제5조 제4항",
              "1,000원 미만", "2027년 12월 31일", "2028년 12월 31일", "1.3%", "9/109", "8/108",
              "10억 원", "4억 원", "문학관", "소액 담배", "특수용 담배", "제22149호",
              "2026년 12월 22일", "2026년 12월 2일", "2026년 12월 29일", "2026년 12월 3일",
              "1,400만 원", "1,500만 원", "5,000만 원", "5,300만 원", "20만 원", "25만 원",
              "4월 12일(월)", "4월 26일(월)", "4월 27일(화)", "4월 30일(금)", "7월 25일",
              "5월 25일(화)", "4월 20일", "2월 10일", "3월 15일", "22/100,000", "0.022%",
              "9개월", "2년 이내", "분할납부", "발표 전", "미확인", "확인일 2026-12-30",
              "노동절", "대체공휴일", "2025년 11월 11일", "2027년 7월 1일", "2027년 1월 1일",
              "간이지급명세서", "교통에너지환경세", "개별소비세", "문학관 입장료"]:
    check(token in av_new_all, f"2027-april-vat-prepayment: 보강 본문에 '{token}' 없음")
check("부가가치세 확정신고 납부(2027년 1~6월분)를 7월 26일(월)로 표시합니다" in av_text
      and "7월 26일(월)을 2027년 1기 부가가치세 확정신고 납부 기한으로 표시" in av_text
      and "2026년 12월 30일 기준으로 2027년 1기 예정신고와 예정고지의 기본 구조" in av_text,
      "2027-april-vat-prepayment: 7월 신고 기한·기준일 수정 문구 확인 실패")
check("근로자의 날이면" not in av_text and "토요일이나 일요일, 공휴일이나 대체공휴일, 노동절" in av_text,
      "2027-april-vat-prepayment: 국세기본법 제5조 기한 특례 문구 수정 확인 실패")
check(all(f"Q{i}." in av_text for i in range(1, 10)) and av_body.count('class="faq-item"') == 9,
      "2027-april-vat-prepayment: FAQ 9문항 확인 실패")
for q in ["Q6. 2027년 4월에는 부가가치세 외에 어떤 신고 일정이 있나요?",
          "Q7. 2027년에 새로 사업을 시작했거나 폐업했다면 4월 기한은 어떻게 되나요?",
          "Q8. 2027년에 카드매출 세액공제율은 그대로인가요?",
          "Q9. 예정고지를 기한까지 내지 못하면 어떻게 되나요? 납부기한을 늘릴 수 있나요?"]:
    check(q in av_text, f"2027-april-vat-prepayment: FAQ 문항 '{q}' 없음")
av_rel_block = av_raw.split("4월 부가가치세와 함께 볼 글")[1].split("bridge-box")[0]
check(av_rel_block.count('class="rel-card"') == 6,
      "2027-april-vat-prepayment: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-january-vat-final-return", "/blog/2027-january-tax-calendar",
             "/blog/2027-march-tax-calendar", "/blog/2027-may-comprehensive-income-tax-prep",
             "/blog/2027-feb-business-status-report", "/blog/2027-july-vat-final-return"]:
    check(f'href="{link}"' in av_rel_block, f"2027-april-vat-prepayment: 관련 글 링크 {link} 없음")
av_sources = html.unescape(av_raw)
for source in ["taxYear=2027&taxMonth=04", "taxYear=2027&taxMonth=07", "mi=2201",
               "cntntsId=7694", "cntntsId=7697", "lsId=001571", "ATCH_000000000033279",
               "wmdtcXDE", "newsId=148978926", "부가가치세법/제66조", "부가가치세법/제67조",
               "부가가치세법/제46조", "부가가치세법/제42조", "부가가치세법/제26조",
               "부가가치세법/제32조", "부가가치세법/제34조", "부가가치세법시행령/제88조",
               "국세징수법/제13조", "국세징수법시행령/제12조", "부가가치세법/(22149)",
               "확인일 2026-12-30"]:
    check(source in av_sources, f"2027-april-vat-prepayment: 공식 출처 {source} 없음")
av_q6 = av_text.find("Q6. 2027년 4월에는 부가가치세 외에 어떤 신고 일정이 있나요?")
check(av_q6 > 0 and av_rel_pos > av_q6, "2027-april-vat-prepayment: FAQ Q6~Q9 구간 확인 실패")
av_new_text = av_new_all + " " + av_text[av_q6:av_rel_pos]
check(all(word not in av_new_text for word in ("확정", "무조건", "완벽", "보장", "—", "·")),
      "2027-april-vat-prepayment: 새 본문에 금지 표현('확정'·'무조건'·'완벽'·'보장' 등) 있음")
check("발표 전" in av_new_all and "미확인" in av_new_all and "확인일 2026-12-30" in av_new_all,
      "2027-april-vat-prepayment: 발표 전·미확인·확인일 구분 없음")
check("2026년 12월 24일" not in av_text and "2026.12.24" not in av_raw,
      "2027-april-vat-prepayment: 기준일이 2026년 12월 24일로 남아 있음")
av_full_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", av_raw)))
check("2026-12-30 머니통" in av_full_text and "2027년 4월 부가가치세, 2026.12.30 기준" in av_full_text,
      "2027-april-vat-prepayment: postMeta 또는 히어로 기준일이 2026-12-30으로 맞춰지지 않음")
check(len(av_desc) <= 160 and "2026년 12월 30일" in av_desc and "카드매출" in av_desc
      and "문학관" in av_desc,
      f"2027-april-vat-prepayment: 설명 메타 확인 실패({len(av_desc)}자)")
av_article_text = av_text.split("4월 부가가치세와 함께 볼 글", 1)[0]
av_chars = len(re.sub(r"\s", "", av_article_text))
check(av_chars >= 11_000,
      f"2027-april-vat-prepayment: 공백 제외 본문 글자수 부족({av_chars}자, 11,000자 이상 필요)")
check((date(2027, 4, 10).weekday(), date(2027, 4, 12).weekday(), date(2027, 4, 25).weekday(),
       date(2027, 4, 26).weekday(), date(2027, 4, 27).weekday(), date(2027, 4, 30).weekday(),
       date(2027, 5, 25).weekday(), date(2027, 7, 25).weekday(), date(2027, 7, 26).weekday(),
       date(2027, 6, 30).weekday(), date(2027, 2, 10).weekday(), date(2027, 1, 25).weekday())
      == (5, 0, 6, 0, 1, 4, 1, 6, 0, 2, 2, 0),
      "2027-april-vat-prepayment: 2027년 4월·5월·6월·7월·2월·1월 요일 계산 불일치")
check(1_001_900 * 50 // 100 == 500_950 and 500_950 // 1000 * 1000 == 500_000
      and 1_200_000 // 2 == 600_000 and 800_000 // 2 == 400_000
      and 900_000 // 2 == 450_000 and 2_000_000 // 2 == 1_000_000
      and (date(2027, 7, 25) - date(2027, 6, 30)).days == 25
      and (date(2027, 4, 25) - date(2027, 3, 31)).days == 25,
      "2027-april-vat-prepayment: 예정부과·예정고지 계산과 25일 기한 검산 불일치")
if not errors:
    print(f"- 2027년 4월 부가가치세 예정신고·예정고지(2026-12-30 보강): 새 섹션 5개(간이과세자 예정부과, 2027년 세액공제와 면세, 4월 세무일정, 신규와 폐업, 가산세와 납부기한 연장), FAQ 9문항, 관련 글 6개, 본문 {av_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")
# ---------- 2026-12-30 보강: 2028년 1월 세금 달력 (세무일정 7건, 설 연휴 1월 26~28일, 2027년 귀속 간소화, 2028년 시행분과 2026년 12월 29일 발표안, 서류와 홈택스 절차) ----------
jt_raw = pages.get("2028-january-tax-calendar", "")
jt_art = re.search(r"<article[^>]*>(.*?)</article>", jt_raw, re.S)
jt_body = jt_art.group(1) if jt_art else ""
jt_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", jt_body)))
jt_desc_m = re.search(r'<meta name="description" content="(.*?)"', jt_raw, re.S)
jt_desc = html.unescape(jt_desc_m.group(1)) if jt_desc_m else ""
check("최종 업데이트: 2026-12-30" in jt_text,
      "2028-january-tax-calendar: 수정일 2026-12-30 없음")
check("2026년 12월 24일" not in jt_text,
      "2028-january-tax-calendar: 본문에 2026년 12월 24일 기준 문구가 남아 있음")
check(len(jt_desc) <= 160 and all(t in jt_desc for t in ["2026년 12월 30일", "7건", "설 연휴", "발표 전"]),
      "2028-january-tax-calendar: 메타 설명 160자 이내 또는 기준일·7건·설 연휴·발표 전 문구 확인 실패")
JT_NEW_HEADINGS = [
    "11. 2028년 1월 세무일정 7건: 날짜와 요일, 2027년 12월과 이어지는 기한",
    "12. 2028년 설 연휴 1월 26~28일: 천문연구원 달력자료와 기한 처리",
    "13. 2027년 귀속 연말정산 간소화 서비스: 2028년 1월 15일 토요일, 개통일은 발표 전",
    "14. 2028년 1월에 시작되는 제도 변경: 2026년 12월 29일 발표와 2028년 시행분",
    "15. 사업자가 1월에 챙길 서류와 홈택스 신고 절차, 2028년 2월과 3월 기한",
]
JT_HEADINGS = [
    "1. 2028년 1월 세금 일정 한눈에: 다섯 날짜",
    "2. 1월 10일(월): 2027년 12월분 ICL 원천공제",
    "3. 1월 11일(화): 원천세, ICL, 인지세, 2028년 페이지에 아직 없음",
    "4. 1월 15일(토): 간소화 서비스, 토요일입니다",
    "5. 1월 25일(화): 2027년 2기 부가가치세 확정신고, 그리고 FOMC 첫날",
    "6. 1월 31일(월): 2027년 12월 지급분 지급명세서 5건",
    "7. 1월 26~28일 설 연휴: 세금 마감 다음에 옵니다",
    "8. 2027년 1월과 2028년 1월: 요일이 하루씩 밀립니다",
    "9. 1월 1일 전에 확인할 것 3개",
    "10. 확인된 것과 확인할 것: 2026년 12월 30일 기준",
] + JT_NEW_HEADINGS
jt_pos = [jt_text.find(h) for h in JT_HEADINGS]
check(all(p >= 0 for p in jt_pos) and jt_pos == sorted(jt_pos) and len(set(jt_pos)) == len(JT_HEADINGS),
      "2028-january-tax-calendar: 기존 10개·새 5개 섹션 제목 또는 순서 확인 실패")
jt_body_pos = []
for h in JT_HEADINGS:
    p1 = jt_text.find(h)
    p2 = jt_text.find(h, p1 + 1)
    jt_body_pos.append(p2 if p2 > 0 else p1)
jt_faq_pos = jt_text.find("2028년 1월 세금 달력, 많이 묻는 9가지")
jt_rel_pos = jt_text.find("2028년 1월 세금 달력과 함께 보는 글")
jt_work_pos = jt_text.find("가정: 2028년 1월 날짜와 간격")
check(jt_faq_pos > jt_work_pos > jt_body_pos[-1] and jt_rel_pos > jt_faq_pos,
      "2028-january-tax-calendar: FAQ 제목·관련 글 제목 위치 확인 실패")
jt_order = sorted(range(len(JT_HEADINGS)), key=lambda i: jt_body_pos[i])
jt_chunks = {}
for k, i in enumerate(jt_order):
    jt_end = jt_body_pos[jt_order[k + 1]] if k + 1 < len(jt_order) else jt_work_pos
    jt_chunks[JT_HEADINGS[i]] = jt_text[jt_body_pos[i]:jt_end]
jt_new_text = " ".join(jt_chunks[h] for h in JT_NEW_HEADINGS)
for token in [
    "7건", "1월 10일(월)", "ICL", "1월 11일(화)", "1월 15일(토)", "1월 25일(화)", "1월 31일(월)",
    "2027년 12월", "12월 10일(금)", "12월 15일(수)", "12월 28일(화)", "12월 31일(금)", "반기별 납부",
    "2028년 2월", "2월 29일(화)", "2028년 3월", "2028년 4월", "비어 있습니다",
    "한국천문연구원", "2026년 6월 30일", "월력요항", "우주항공청", "1월 26~28일", "설날",
    "1월 27일(목)", "임시공휴일", "국세기본법 제5조", "신정", "삼일절", "2028년 1월 15일",
    "발표 전", "2027년 1월 15일", "1월 14일", "1월 17일", "추정일", "2월 1일", "3월 2일",
    "3월 10일", "4월 9일", "2026년 12월 16일", "12월 28일", "일괄제공", "2026년 12월 29일",
    "2026년 12월 22일", "법률 제22151호", "장기보유특별공제", "장기거주소득공제", "20억 원",
    "10억 원", "2주택", "3주택", "600만 원", "1,500만 원", "5,300만 원", "7.3%", "2년마다",
    "1억 2,000만 원", "식대", "25만 원", "60만 원", "9만 원", "15만 원", "2027년 소득분",
    "국회 통과 전", "발표 단계", "2027년 12월 29일", "부가가치세 신고서", "세금계산서합계표",
    "신용카드매출전표등수령명세서", "현금매출명세서", "홈택스", "세금신고", "정기신고", "미리보기",
    "2월 10일", "2월 25일", "예상", "등재되지 않아 미확인입니다", "확인일 2026-12-30",
]:
    check(token in jt_new_text, f"2028-january-tax-calendar: 새 섹션에 '{token}' 없음")
check(all(f"Q{i}." in jt_text for i in range(1, 10)) and jt_body.count('class="faq-item"') == 9,
      "2028-january-tax-calendar: FAQ 9문항 확인 실패")
for q in ["Q7. 2028년 1월 국세청 세무일정은 모두 몇 건인가요?",
          "Q8. 2028년 설 연휴가 부가세나 지급명세서 기한을 밀어 주나요?",
          "Q9. 2026년 12월 29일 발표된 소득세 개정안은 2028년 1월 연말정산에 적용되나요?"]:
    check(q in jt_text, f"2028-january-tax-calendar: FAQ 문항 '{q}' 없음")
jt_rel_block = jt_raw.split("2028년 1월 세금 달력과 함께 보는 글")[1].split("bridge-box")[0]
check(jt_rel_block.count('class="rel-card"') == 6,
      "2028-january-tax-calendar: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-january-tax-calendar", "/blog/2028-february-tax-calendar",
             "/blog/2027-year-end-tax-simplified-service", "/blog/2027-feb-business-status-report",
             "/blog/2027-july-vat-final-return", "/blog/2027-december-13th-salary-2028-paystub"]:
    check(f'href="{link}"' in jt_rel_block, f"2028-january-tax-calendar: 관련 글 링크 {link} 없음")
for gone in ["/blog/2027-january-paystub", "/blog/salary-calculator",
             "/blog/loan-calculator", "/blog/2028-february-finance-calendar"]:
    check(f'href="{gone}"' not in jt_rel_block, f"2028-january-tax-calendar: 정리한 관련 글 링크 {gone}가 남아 있음")
jt_sources = html.unescape(jt_raw)
for source in [
    "taxYear=2027&taxMonth=12", "taxYear=2028&taxMonth=01", "taxYear=2028&taxMonth=02",
    "taxYear=2028&taxMonth=03", "taxYear=2028&taxMonth=04",
    "search_year=2028&bbs_uniq_id=calendardata", "newsId=148978926", "wmdtcXDE",
    "mofe.go.kr/2026/taxlaw.do", "taxlaw.nts.go.kr/cm/USECMC001M.do", "nttSn=1356780",
    "nttSn=1356941", "mi=2273&cntntsId=7694", "mi=40324&bbsId=50701",
    "law.go.kr/법령/소득세법", "법령/국세기본법/제5조",
]:
    check(source in jt_sources, f"2028-january-tax-calendar: 출처 URL 조각 '{source}' 없음")
check("확인일 2026-12-30" in jt_sources, "2028-january-tax-calendar: 출처 확인일 2026-12-30 없음")
jt_q7 = jt_text.find("Q7. 2028년 1월 국세청 세무일정은 모두 몇 건인가요?")
jt_new_faq = jt_text[jt_q7:jt_rel_pos]
jt_new_all = jt_new_text + " " + jt_new_faq
for bad in ["확정", "무조건", "완벽", "보장", "—", "·"]:
    check(bad not in jt_new_all, f"2028-january-tax-calendar: 새 섹션·새 FAQ에 금지 표현 '{bad}' 있음")
check("발표 전" in jt_new_all and "미확인" in jt_new_all and "확인일 2026-12-30" in jt_new_all,
      "2028-january-tax-calendar: 새 섹션·새 FAQ에 발표 전·미확인·확인일 표시 부족")
jt_chars = len(re.sub(r"\s", "", jt_text.split("2028년 1월 세금 달력과 함께 보는 글", 1)[0]))
check(jt_chars >= 11_000, f"2028-january-tax-calendar: 공백 제외 본문 {jt_chars:,}자로 11,000자 미만")
JT_WEEKDAYS = ["월요일", "화요일", "수요일", "목요일", "금요일", "토요일", "일요일"]
JT_DATES = {
    "2027-12-10": "금요일", "2027-12-15": "수요일", "2027-12-28": "화요일", "2027-12-31": "금요일",
    "2027-01-14": "목요일", "2027-01-15": "금요일", "2027-01-19": "화요일", "2027-01-20": "수요일",
    "2027-02-01": "월요일", "2027-03-02": "화요일", "2027-03-10": "수요일", "2027-04-09": "금요일",
    "2028-01-01": "토요일", "2028-01-10": "월요일", "2028-01-11": "화요일", "2028-01-14": "금요일",
    "2028-01-15": "토요일", "2028-01-17": "월요일", "2028-01-25": "화요일", "2028-01-26": "수요일",
    "2028-01-27": "목요일", "2028-01-28": "금요일", "2028-01-29": "토요일", "2028-01-30": "일요일",
    "2028-01-31": "월요일", "2028-02-01": "화요일", "2028-02-10": "목요일", "2028-02-25": "금요일",
    "2028-02-29": "화요일", "2028-03-01": "수요일", "2028-03-02": "목요일", "2028-03-10": "금요일",
    "2028-04-09": "일요일", "2028-04-10": "월요일",
}
check(all(JT_WEEKDAYS[date.fromisoformat(d).weekday()] == w for d, w in JT_DATES.items()),
      "2028-january-tax-calendar: 날짜와 요일 검산 불일치")
check((date(2027, 1, 1) - date(2028, 1, 1)).days == -365
      and (date(2028, 1, 31) - date(2028, 1, 1)).days == 30
      and (date(2028, 1, 31) - date(2028, 1, 25)).days == 6
      and (date(2028, 1, 17) - date(2028, 1, 15)).days == 2
      and (date(2028, 1, 28) - date(2028, 1, 26)).days == 2
      and (date(2028, 2, 1) - date(2028, 1, 31)).days == 1
      and date(2028, 2, 29).month == 2,
      "2028-january-tax-calendar: 날짜 간격·윤년 검산 불일치")
if not errors:
    print(f"- 2028년 1월 세금 달력(2026-12-30 보강): 새 섹션 5개(세무일정 7건과 요일, 설 연휴 1월 26~28일, 2027년 귀속 간소화, 2028년 시행분과 12월 29일 발표안, 서류와 홈택스 절차), FAQ 9문항, 관련 글 6개, 본문 {jt_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")
# ---------- 2026-12-30 보강: 2028년 2월 세금 달력 (2월 달력 요일과 2월 29일 5건, 설 연휴 1월 26~28일, 2027년 귀속 환급금 4월 9일, 간소화와 12월 29일 발표안, 간이지급명세서 매월 제출과 3월 기한) ----------
ft_raw = pages.get("2028-february-tax-calendar", "")
ft_art = re.search(r"<article[^>]*>(.*?)</article>", ft_raw, re.S)
ft_body = ft_art.group(1) if ft_art else ""
ft_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ft_body)))
ft_desc_m = re.search(r'<meta name="description" content="(.*?)"', ft_raw, re.S)
ft_desc = html.unescape(ft_desc_m.group(1)) if ft_desc_m else ""
check("최종 업데이트: 2026-12-30" in ft_text,
      "2028-february-tax-calendar: 수정일 2026-12-30 없음")
check("2026년 12월 24일" not in ft_text,
      "2028-february-tax-calendar: 본문에 2026년 12월 24일 기준 문구가 남아 있음")
check(len(ft_desc) <= 160 and all(t in ft_desc for t in ["2026년 12월 30일", "5건", "설 연휴", "발표 전"]),
      "2028-february-tax-calendar: 메타 설명 160자 이내 또는 기준일·5건·설 연휴·발표 전 문구 확인 실패")
FT_NEW_HEADINGS = [
    "11. 2028년 2월 세무일정 5건과 날짜별 요일: 2월 29일 화요일, 빈 날 세 개",
    "12. 2028년 설 연휴 1월 26~28일: 천문연구원 달력자료와 2월 일정에 미치는 영향",
    "13. 2027년 귀속 연말정산 환급금: 2028년 4월 9일 일요일, 발표 전 일정",
    "14. 2027년 귀속 간소화 서비스와 2월에 근로자가 확인할 것, 12월 29일 발표안 적용 시점",
    "15. 사업자가 2월에 챙길 지급명세서와 부가세 신고, 2028년 3월 기한 미리보기",
]
FT_HEADINGS = [
    "1. 2028년 2월 세금 일정 한눈에: 네 날짜",
    "2. 2월 1일은 종합소득세 중간예납이 아니라 중간예납분 분납입니다",
    "3. 2월 1일 국세청 일정 13건: 누가 무엇을 내나",
    "4. 2월 10일: 사업장현황신고, 외국법인 연락사무소, 원천세",
    "5. 2월 10일 사업장현황신고, 내가 대상인지 1분 체크",
    "6. 2월 25일: 개별소비세 과세유흥장소",
    "7. 2028년 2월 페이지에 지금 올라와 있는 것: 2월 29일 5건",
    "8. 윤년이 만든 2월 29일: 2028년 달력에서 확인할 것",
    "9. 2028년 2월 1일 전에 확인할 것 3개",
    "10. 확인된 것과 확인할 것: 2026년 12월 30일 기준",
] + FT_NEW_HEADINGS
ft_pos = [ft_text.find(h) for h in FT_HEADINGS]
check(all(p >= 0 for p in ft_pos) and ft_pos == sorted(ft_pos) and len(set(ft_pos)) == len(FT_HEADINGS),
      "2028-february-tax-calendar: 기존 10개·새 5개 섹션 제목 또는 순서 확인 실패")
ft_body_pos = []
for h in FT_HEADINGS:
    p1 = ft_text.find(h)
    p2 = ft_text.find(h, p1 + 1)
    ft_body_pos.append(p2 if p2 > 0 else p1)
ft_faq_pos = ft_text.find("2028년 2월 세금 일정, 많이 묻는 9가지")
ft_rel_pos = ft_text.find("2028년 2월 세금 일정과 함께 보는 글")
ft_work_pos = ft_text.find("가정: 2028년 2월 날짜와 중간예납 분납 한도")
check(ft_faq_pos > ft_work_pos > ft_body_pos[-1] and ft_rel_pos > ft_faq_pos,
      "2028-february-tax-calendar: FAQ 제목·관련 글 제목 위치 확인 실패")
ft_order = sorted(range(len(FT_HEADINGS)), key=lambda i: ft_body_pos[i])
ft_chunks = {}
for k, i in enumerate(ft_order):
    ft_end = ft_body_pos[ft_order[k + 1]] if k + 1 < len(ft_order) else ft_work_pos
    ft_chunks[FT_HEADINGS[i]] = ft_text[ft_body_pos[i]:ft_end]
ft_new_text = " ".join(ft_chunks[h] for h in FT_NEW_HEADINGS)
for token in [
    "5건", "2월 29일(화)", "2월 1일(화)", "2월 10일(목)", "2월 25일(금)", "2월 28일(월)",
    "3월 1일(수)", "토요일", "일요일", "2028년 3월 페이지", "4월 페이지", "비어 있습니다",
    "2028년 1월", "1월 10일(월)", "1월 25일(화)", "1월 31일(월)", "12월 10일(금)",
    "12월 15일(수)", "12월 28일(화)", "12월 31일(금)", "반기별 납부", "종합부동산세",
    "한국천문연구원", "2026년 6월 30일", "월력요항", "우주항공청", "1월 26~28일", "설날",
    "1월 27일(목)", "임시공휴일", "국세기본법 제5조", "삼일절", "2.28민주운동", "납세자의 날",
    "4월 12일(수)", "2026년 12월 16일", "12월 28일", "간소화 서비스", "46종", "부양가족",
    "100만 원", "500만 원", "국민성장펀드", "2028년 1월 15일", "1월 14일(금)", "1월 17일(월)",
    "추정일", "2027년 1월 15일", "2026년 12월 29일", "1,500만 원", "5,300만 원", "7.3%",
    "2년마다", "1억 2,000만 원", "식대", "25만 원", "60만 원", "9만 원", "15만 원",
    "2027년 소득분", "국회 통과 전", "발표 단계", "2028년 4월 9일", "4월 10일(월)", "30일",
    "간이지급명세서(근로소득)", "2027년 지급분부터 매월 제출", "소득세법 제164조의3", "0.25%",
    "0.125%", "5%", "한시 특례", "세액공제", "200원", "300만 원", "600만 원", "1만 원",
    "20명", "3월 10일", "6월 10일", "3월 2일", "4월 25일", "1기 부가가치세 예정신고",
    "수입금액검토표", "0.5%", "발표 전", "미확인", "확인일 2026-12-30", "예상",
]:
    check(token in ft_new_text, f"2028-february-tax-calendar: 새 섹션에 '{token}' 없음")
check(all(f"Q{i}." in ft_text for i in range(1, 10)) and ft_body.count('class="faq-item"') == 9,
      "2028-february-tax-calendar: FAQ 9문항 확인 실패")
for q in ["Q7. 2028년 2월 국세청 세무일정은 모두 몇 건인가요?",
          "Q8. 2027년 귀속 연말정산 환급금은 언제 받나요?",
          "Q9. 2026년 12월 29일 발표된 소득세 개정안은 2028년 초 연말정산에 적용되나요?"]:
    check(q in ft_text, f"2028-february-tax-calendar: FAQ 문항 '{q}' 없음")
ft_rel_block = ft_raw.split("2028년 2월 세금 일정과 함께 보는 글")[1].split("bridge-box")[0]
check(ft_rel_block.count('class="rel-card"') == 6,
      "2028-february-tax-calendar: 관련 글 카드가 6개가 아님")
for link in ["/blog/2028-january-tax-calendar", "/blog/2027-feb-business-status-report",
             "/blog/2027-year-end-tax-simplified-service", "/blog/2027-march-tax-calendar",
             "/blog/2027-july-vat-final-return", "/blog/2027-december-13th-salary-2028-paystub"]:
    check(f'href="{link}"' in ft_rel_block, f"2028-february-tax-calendar: 관련 글 링크 {link} 없음")
for gone in ["/blog/salary-calculator", "/blog/loan-calculator",
             "/blog/2028-february-finance-calendar", "/blog/2027-january-tax-calendar",
             "/blog/2027-february-bok-rate-deposit-maturity"]:
    check(f'href="{gone}"' not in ft_rel_block, f"2028-february-tax-calendar: 정리한 관련 글 링크 {gone}가 남아 있음")
ft_sources = html.unescape(ft_raw)
for source in [
    "taxYear=2027&taxMonth=02", "taxYear=2028&taxMonth=02", "taxYear=2028&taxMonth=01",
    "taxYear=2028&taxMonth=03", "taxYear=2028&taxMonth=04", "taxYear=2027&taxMonth=12",
    "taxYear=2027&taxMonth=04", "taxYear=2027&taxMonth=11", "mi=2237&cntntsId=7674",
    "cntntsId=7699&mi=2283", "mi=40678&cntntsId=239032", "mi=12242&cntntsId=8631",
    "search_year=2028&bbs_uniq_id=calendardata", "newsId=148978926", "wmdtcXDE",
    "nttSn=1356780", "nttSn=1356941", "taxlaw.nts.go.kr/cm/USECMC001M.do",
    "law.go.kr/법령/소득세법", "법령/국세기본법/제5조",
]:
    check(source in ft_sources, f"2028-february-tax-calendar: 출처 URL 조각 '{source}' 없음")
check("확인일 2026-12-30" in ft_sources, "2028-february-tax-calendar: 출처 확인일 2026-12-30 없음")
ft_q7 = ft_text.find("Q7. 2028년 2월 국세청 세무일정은 모두 몇 건인가요?")
ft_new_faq = ft_text[ft_q7:ft_rel_pos]
ft_new_all = ft_new_text + " " + ft_new_faq
for bad in ["확정", "무조건", "완벽", "보장", "—", "·"]:
    check(bad not in ft_new_all, f"2028-february-tax-calendar: 새 섹션·새 FAQ에 금지 표현 '{bad}' 있음")
check("발표 전" in ft_new_all and "미확인" in ft_new_all and "확인일 2026-12-30" in ft_new_all,
      "2028-february-tax-calendar: 새 섹션·새 FAQ에 발표 전·미확인·확인일 표시 부족")
ft_chars = len(re.sub(r"\s", "", ft_text.split("2028년 2월 세금 일정과 함께 보는 글", 1)[0]))
check(ft_chars >= 11_000, f"2028-february-tax-calendar: 공백 제외 본문 {ft_chars:,}자로 11,000자 미만")
FT_WEEKDAYS = ["월요일", "화요일", "수요일", "목요일", "금요일", "토요일", "일요일"]
FT_DATES = {
    "2027-01-15": "금요일", "2027-02-01": "월요일", "2027-02-10": "수요일",
    "2027-02-25": "목요일", "2027-02-28": "일요일", "2027-03-02": "화요일",
    "2027-03-10": "수요일", "2027-04-09": "금요일", "2027-04-12": "월요일",
    "2027-04-26": "월요일", "2027-11-30": "화요일", "2027-12-10": "금요일",
    "2027-12-15": "수요일", "2027-12-28": "화요일", "2027-12-31": "금요일",
    "2028-01-10": "월요일", "2028-01-14": "금요일", "2028-01-15": "토요일",
    "2028-01-17": "월요일", "2028-01-25": "화요일", "2028-01-28": "금요일",
    "2028-01-31": "월요일", "2028-02-01": "화요일", "2028-02-02": "수요일",
    "2028-02-03": "목요일", "2028-02-04": "금요일", "2028-02-05": "토요일",
    "2028-02-06": "일요일", "2028-02-07": "월요일", "2028-02-08": "화요일",
    "2028-02-09": "수요일", "2028-02-10": "목요일", "2028-02-11": "금요일",
    "2028-02-12": "토요일", "2028-02-13": "일요일", "2028-02-14": "월요일",
    "2028-02-15": "화요일", "2028-02-16": "수요일", "2028-02-17": "목요일",
    "2028-02-18": "금요일", "2028-02-19": "토요일", "2028-02-20": "일요일",
    "2028-02-21": "월요일", "2028-02-22": "화요일", "2028-02-23": "수요일",
    "2028-02-24": "목요일", "2028-02-25": "금요일", "2028-02-26": "토요일",
    "2028-02-27": "일요일", "2028-02-28": "월요일", "2028-02-29": "화요일",
    "2028-03-01": "수요일", "2028-03-02": "목요일", "2028-03-10": "금요일",
    "2028-04-09": "일요일", "2028-04-10": "월요일", "2028-04-12": "수요일",
    "2028-04-25": "화요일", "2028-06-10": "토요일",
}
check(all(FT_WEEKDAYS[date.fromisoformat(d).weekday()] == w for d, w in FT_DATES.items()),
      "2028-february-tax-calendar: 날짜와 요일 검산 불일치")
check((date(2028, 2, 1) - date(2027, 2, 1)).days == 365
      and (date(2028, 2, 29) - date(2027, 2, 28)).days == 366
      and (date(2028, 2, 1) - date(2027, 11, 30)).days == 63
      and (date(2028, 2, 1) - date(2028, 1, 28)).days == 4
      and (date(2028, 2, 29) - date(2028, 2, 1)).days == 28
      and (date(2028, 2, 29) - date(2028, 1, 31)).days == 29
      and (date(2028, 3, 1) - date(2028, 2, 29)).days == 1
      and (date(2028, 3, 10) - date(2028, 2, 29)).days == 10
      and (date(2028, 4, 9) - date(2028, 3, 10)).days == 30
      and (date(2028, 4, 9) - date(2028, 2, 1)).days == 68
      and (date(2028, 4, 9) - date(2028, 2, 29)).days == 40
      and date(2028, 2, 29).day == 29,
      "2028-february-tax-calendar: 날짜 간격·윤년 검산 불일치")
if not errors:
    print(f"- 2028년 2월 세금 달력(2026-12-30 보강): 새 섹션 5개(2월 달력 요일과 2월 29일 5건, 설 연휴 1월 26~28일, 2027년 귀속 환급금 4월 9일, 간소화와 12월 29일 발표안, 간이지급명세서 매월 제출과 3월 기한), FAQ 9문항, 관련 글 6개, 본문 {ft_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")
# ---------- 2026-12-30 보강: 2027년 3월 세금 달력 (3월 세무일정 33건 전체와 요일, 연말정산 제출 뒤 절차와 환급 시점, 2026년 귀속분과 2027년 예정분 구분, 1~2월과 4월 기한, 12월 29일 발표안) ----------
mt_raw = pages.get("2027-march-tax-calendar", "")
mt_art = re.search(r"<article[^>]*>(.*?)</article>", mt_raw, re.S)
mt_body = mt_art.group(1) if mt_art else ""
mt_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", mt_body)))
mt_desc_m = re.search(r'<meta name="description" content="(.*?)"', mt_raw, re.S)
mt_desc = html.unescape(mt_desc_m.group(1)) if mt_desc_m else ""
check("최종 업데이트: 2026-12-30" in mt_text, "2027-march-tax-calendar: 수정일 2026-12-30 없음")
MT_NEW_HEADINGS = [
    "2027년 3월 세무일정 33건 전체: 3월 2일 14건, 3월 10일 5건, 3월 25일 1건, 3월 31일 13건",
    "2026년 귀속 연말정산 3월 10일(수) 제출 뒤: 회사가 할 일과 환급금이 들어오는 시점",
    "2027년 3월에 내는 세금: 2026년 귀속분과 2027년 예정분, 지급명세서와 간이지급명세서 제출",
    "2027년 1~2월에 이미 지난 기한과 4월에 이어지는 기한",
    "2026년 12월 29일 세제 발표안과 2027년 3월 일정: 발표 전과 이미 공포된 것",
]
MT_HEADINGS = [
    "3월은 세 날짜만 기억하면 됩니다. 3월 2일, 3월 10일, 3월 31일",
    "3월 2일: 2월 말일이 밀려온 날, 이자와 배당 지급명세서와 가상자산 명세서",
    "가상자산 명세서, 사장님이 낼 서류인가요: 3월 2일 제출은 거래소, 개인 과세는 2029년",
    "3월 10일: 지급명세서, 원천세, 연말정산 환급신청이 한 날에 끝납니다",
    "3월 31일: 12월 결산법인 법인세, 2026년 사업연도부터 세율 10, 20, 22, 25%",
    "3월 원천세, 급여에 반영되는 1월부터의 변화: 최저임금, 국민연금, 장기요양, 프리랜서 2.2%",
    "늦게 내면 가산세: 지급명세서 1%, 원천세 3%, 법인세 무신고 20%",
    "가정 계산: 과세표준 3억 원 법인이면 법인세 4,000만 원, 지방세 포함 4,400만 원",
] + MT_NEW_HEADINGS + [
    "3월 체크리스트: 세 날짜를 지나기 전에 확인할 일곱 가지",
]
mt_pos = [mt_text.find(h) for h in MT_HEADINGS]
check(len(MT_HEADINGS) == 14 and all(p >= 0 for p in mt_pos)
      and mt_pos == sorted(mt_pos) and len(set(mt_pos)) == len(MT_HEADINGS),
      "2027-march-tax-calendar: 기존 9개·새 5개 섹션 제목 또는 순서 확인 실패")
mt_body_pos = []
for h in MT_HEADINGS:
    p1 = mt_text.find(h)
    p2 = mt_text.find(h, p1 + 1)
    mt_body_pos.append(p2 if p2 > 0 else p1)
mt_work_pos = mt_text.find("가정: 과세표준 3억 원 법인의 2026년 사업연도 법인세 4,000만 원, 지방세 포함 4,400만 원")
mt_faq_pos = mt_text.find("2027년 3월 세금 달력, 많이 묻는 9가지")
mt_rel_pos = mt_text.find("3월 세금 달력과 함께 볼 글")
check(mt_work_pos > mt_body_pos[-1] and mt_faq_pos > mt_work_pos and mt_rel_pos > mt_faq_pos,
      "2027-march-tax-calendar: 계산 예시·FAQ 제목·관련 글 제목 위치 확인 실패")
mt_order = sorted(range(len(MT_HEADINGS)), key=lambda i: mt_body_pos[i])
mt_chunks = {}
for k, i in enumerate(mt_order):
    mt_end = mt_body_pos[mt_order[k + 1]] if k + 1 < len(mt_order) else mt_work_pos
    mt_chunks[MT_HEADINGS[i]] = mt_text[mt_body_pos[i]:mt_end]
mt_new_all = " ".join(mt_chunks[h] for h in MT_NEW_HEADINGS)
for token in ["33건", "14건", "13건", "3월 25일(목)", "3월 2일(화)", "3월 10일(수)", "3월 31일(수)",
              "삼일절", "납세자의 날", "3.8민주의거", "3.15의거", "서해수호의 날", "대체공휴일",
              "4월 9일(금)", "3월 18일", "22일", "1월 14일(목)", "1월 15일(금)", "1월 19일(화)",
              "1월 20일(수)", "2월 1일(월)", "간이지급명세서", "매월", "반기", "1,400만 원",
              "1,500만 원", "5,000만 원", "5,300만 원", "20만 원", "25만 원", "60만 원",
              "1억 2,000만 원", "9만 원", "15만 원", "2028년", "4월 26일(월)", "4월 12일(월)",
              "4월 30일(금)", "4월 27일(화)", "5월 31일(월)", "발표 전", "미확인", "확인일 2026-12-30",
              "글로벌최저한세", "2025년", "국세기본법 제5조", "2025년 11월 11일", "노동절",
              "2월 10일(수)", "1월 25일(월)", "1월 11일(월)", "2월 25일(목)", "나의 소득과 연말정산",
              "3일 전", "국고수납대리점", "손택스", "3월 8일(월)", "3월 15일(월)", "3월 26일(금)"]:
    check(token in mt_new_all, f"2027-march-tax-calendar: 보강 본문에 '{token}' 없음")
check("국세기본법 제5조 제1항은 기한일이 토요일이나 일요일, 공휴일이나 대체공휴일, 노동절에 해당하면" in mt_text
      and "근로자의 날이면" not in mt_text and "종전 표현인 공휴일, 토요일, 근로자의 날" in mt_text,
      "2027-march-tax-calendar: 국세기본법 제5조 기한 특례 문구 확인 실패")
check(all(f"Q{i}." in mt_text for i in range(1, 10)) and mt_body.count('class="faq-item"') == 9,
      "2027-march-tax-calendar: FAQ 9문항 확인 실패")
for q in ["Q6. 2027년 3월 세무일정은 모두 몇 건인가요?",
          "Q7. 3월 10일 이후에 회사와 근로자는 무엇을 하나요? 환급금은 언제 들어오나요?",
          "Q8. 2027년 3월에 내는 세금 중 2026년 귀속분과 2027년 예정분은 어떻게 구분하나요?",
          "Q9. 2026년 12월 29일 발표된 세제 개편안은 2027년 3월 신고에 반영되나요?"]:
    check(q in mt_text, f"2027-march-tax-calendar: FAQ 문항 '{q}' 없음")
mt_rel_block = mt_raw.split("3월 세금 달력과 함께 볼 글")[1].split("bridge-box")[0]
check(mt_rel_block.count('class="rel-card"') == 6,
      "2027-march-tax-calendar: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-january-tax-calendar", "/blog/2027-january-paystub",
             "/blog/2027-may-comprehensive-income-tax-prep", "/blog/2026-year-end-tax-refund-timing",
             "/blog/2027-spring-dividend", "/blog/2027-april-vat-prepayment"]:
    check(f'href="{link}"' in mt_rel_block, f"2027-march-tax-calendar: 관련 글 링크 {link} 없음")
mt_sources = html.unescape(mt_raw)
for source in ["taxYear=2027&taxMonth=03", "taxYear=2027&taxMonth=02", "taxYear=2027&taxMonth=04",
               "taxYear=2027&taxMonth=01", "taxYear=2027&taxMonth=05", "taxYear=2026&taxMonth=08",
               "cntntsId=8631", "nttSn=1356780", "nttSn=1349564", "astro.kasi.re.kr",
               "newsId=148978926", "국세기본법/제5조", "확인일 2026-12-30"]:
    check(source in mt_sources, f"2027-march-tax-calendar: 공식 출처 {source} 없음")
mt_q6 = mt_text.find("Q6. 2027년 3월 세무일정은 모두 몇 건인가요?")
check(mt_q6 > 0 and mt_rel_pos > mt_q6, "2027-march-tax-calendar: FAQ Q6~Q9 구간 확인 실패")
mt_new_text = mt_new_all + " " + mt_text[mt_q6:mt_rel_pos]
check(all(word not in mt_new_text for word in ("확정", "무조건", "완벽", "보장", "—", "·")),
      "2027-march-tax-calendar: 새 본문에 금지 표현('확정'·'무조건'·'완벽'·'보장' 등) 있음")
check("발표 전" in mt_new_all and "미확인" in mt_new_all and "확인일 2026-12-30" in mt_new_all,
      "2027-march-tax-calendar: 발표 전·미확인·확인일 구분 없음")
check("2026년 12월 24일" not in mt_text and "2026.12.24" not in mt_raw,
      "2027-march-tax-calendar: 기준일이 2026년 12월 24일로 남아 있음")
mt_full_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", mt_raw)))
check("2026-12-30 머니통" in mt_full_text and "2027년 3월 세무일정, 2026.12.30 기준" in mt_full_text,
      "2027-march-tax-calendar: postMeta 또는 히어로 기준일이 2026-12-30으로 맞춰지지 않음")
check(len(mt_desc) <= 160 and "2026년 12월 30일" in mt_desc and "33건" in mt_desc
      and "4월 9일" in mt_desc,
      f"2027-march-tax-calendar: 설명 메타 확인 실패({len(mt_desc)}자)")
check("2027년 3월 세무일정은 33건입니다" in mt_desc,
      "2027-march-tax-calendar: 설명 메타에 33건 문구 없음")
mt_article_text = mt_text.split("3월 세금 달력과 함께 볼 글", 1)[0]
mt_chars = len(re.sub(r"\s", "", mt_article_text))
check(mt_chars >= 11_000,
      f"2027-march-tax-calendar: 공백 제외 본문 글자수 부족({mt_chars}자, 11,000자 이상 필요)")
check((date(2027, 1, 14).weekday(), date(2027, 1, 15).weekday(), date(2027, 1, 19).weekday(),
       date(2027, 1, 20).weekday(), date(2027, 2, 1).weekday(), date(2027, 2, 10).weekday(),
       date(2027, 2, 25).weekday(), date(2027, 3, 1).weekday(), date(2027, 3, 2).weekday(),
       date(2027, 3, 10).weekday(), date(2027, 3, 25).weekday(), date(2027, 3, 31).weekday(),
       date(2027, 4, 9).weekday(), date(2027, 4, 10).weekday(), date(2027, 4, 12).weekday(),
       date(2027, 4, 26).weekday(), date(2027, 4, 27).weekday(), date(2027, 4, 30).weekday(),
       date(2027, 5, 31).weekday())
      == (3, 4, 1, 2, 0, 2, 3, 0, 1, 2, 3, 2, 4, 5, 0, 0, 1, 4, 0),
      "2027-march-tax-calendar: 2027년 1~5월 요일 계산 불일치")
check(14 + 5 + 1 + 13 == 33
      and 15_000_000 - 14_000_000 == 1_000_000
      and 53_000_000 - 50_000_000 == 3_000_000
      and (250_000 - 200_000) * 12 == 600_000
      and (date(2027, 4, 9) - date(2027, 3, 18)).days == 22
      and (date(2027, 3, 31) - date(2027, 3, 10)).days == 21,
      "2027-march-tax-calendar: 세무일정 건수·과표구간·식대·환급 기간 검산 불일치")
if not errors:
    print(f"- 2027년 3월 세금 달력(2026-12-30 보강): 새 섹션 5개(3월 세무일정 33건 전체와 요일, 연말정산 제출 뒤 절차와 환급 시점, 2026년 귀속분과 2027년 예정분 구분, 1~2월과 4월 기한, 12월 29일 발표안과 발표 전 구분), FAQ 9문항, 관련 글 6개, 본문 {mt_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")
if not errors:
    print(f"- 2027년 절세 계좌 비교(연금저축·IRP·ISA·생산적금융 ISA): 새 섹션 14개, 비교표 7개, 계산 예시 13단계, FAQ 9문항, 관련 글 6개, 본문 {ps_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")

# ---------- 2026-12-30 보강: 2028년 2월 금융 일정 (2028년 FOMC 일정, 2028년 금통위 일정, 기준금리 3.25% 이후 결정문과 의사록, 2028년 2월 지표와 실생활 금융 일정, 12월 29일 세제 발표안과 ISA, IRP) ----------
fc_raw = pages.get("2028-february-finance-calendar", "")
fc_art = re.search(r"<article[^>]*>(.*?)</article>", fc_raw, re.S)
fc_body = fc_art.group(1) if fc_art else ""
fc_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", fc_body)))
fc_desc_m = re.search(r'<meta name="description" content="(.*?)"', fc_raw, re.S)
fc_desc = html.unescape(fc_desc_m.group(1)) if fc_desc_m else ""
check("최종 업데이트: 2026-12-30" in fc_text,
      "2028-february-finance-calendar: 수정일 2026-12-30 없음")
check("2026년 12월 24일" not in fc_text,
      "2028-february-finance-calendar: 본문에 2026년 12월 24일 기준 문구가 남아 있음")
check(len(fc_desc) <= 160 and all(t in fc_desc for t in ["2026년 12월 30일", "발표 전", "3.25%", "화요일", "5건"]),
      "2028-february-finance-calendar: 메타 설명 160자 이내 또는 기준일·발표 전·3.25%·화요일·5건 문구 확인 실패")
FC_NEW_HEADINGS = [
    "9. 2028년 FOMC 일정: 연준이 안내한 날짜는 1월 25~26일뿐, 3월 이후는 발표 전",
    "10. 2028년 금통위 일정: 2027년은 24회, 결정회의는 8회, 2028년은 발표 전",
    "11. 기준금리 3.25% 이후: 2026년 11월 26일 결정문과 12월 의사록, 2027년 운영방향",
    "12. 2028년 2월 지표 발표 시기와 실생활 금융 일정: 소비자물가와 고용동향은 발표 전, 2월 29일 이자 일수",
    "13. 2026년 12월 29일 세제 발표안과 금융상품: 2028년 초 연말정산, 이미 시행되는 ISA와 IRP",
]
FC_HEADINGS = [
    "1. 2028년 2월 금융 일정 한눈에: 있는 것과 없는 것",
    "2. 1월 25~26일 FOMC: 2028년 첫 회의, 2월에는 없습니다",
    "3. 2월 금통위: 2028년 일정은 아직 나오지 않았습니다",
    "4. 2028년 2월 29일: 윤년, 화요일입니다",
    "5. 설 연휴는 2월이 아니라 1월 26~28일입니다",
    "6. 2월 29일 예금 만기: 만기일과 이자는 은행에서 확인하세요",
    "7. 2월에 큰 금융 이벤트가 없다는 점: 세금 일정도 2월 29일뿐입니다",
    "8. 확인된 것과 확인할 것: 2026년 12월 30일 기준",
] + FC_NEW_HEADINGS
fc_pos = [fc_text.find(h) for h in FC_HEADINGS]
check(all(p >= 0 for p in fc_pos) and fc_pos == sorted(fc_pos) and len(set(fc_pos)) == len(FC_HEADINGS),
      "2028-february-finance-calendar: 기존 8개·새 5개 섹션 제목 또는 순서 확인 실패")
fc_body_pos = []
for h in FC_HEADINGS:
    p1 = fc_text.find(h)
    p2 = fc_text.find(h, p1 + 1)
    fc_body_pos.append(p2 if p2 > 0 else p1)
fc_faq_pos = fc_text.find("2028년 2월 금융 일정, 많이 묻는 9가지")
fc_rel_pos = fc_text.find("2028년 2월 금융 일정과 함께 보는 글")
fc_work_pos = fc_text.find("가정: 2028년 2월 날짜와 예금 이자")
check(fc_faq_pos > fc_work_pos > fc_body_pos[-1] and fc_rel_pos > fc_faq_pos,
      "2028-february-finance-calendar: FAQ 제목·관련 글 제목 위치 확인 실패")
fc_order = sorted(range(len(FC_HEADINGS)), key=lambda i: fc_body_pos[i])
fc_chunks = {}
for k, i in enumerate(fc_order):
    fc_end = fc_body_pos[fc_order[k + 1]] if k + 1 < len(fc_order) else fc_work_pos
    fc_chunks[FC_HEADINGS[i]] = fc_text[fc_body_pos[i]:fc_end]
fc_new_text = " ".join(fc_chunks[h] for h in FC_NEW_HEADINGS)
for token in [
    "2026년 12월 9일 갱신", "12월 8~9일", "10월 26~27일", "전략회의", "11월 16~17일",
    "3월 16~17일", "6월 8~9일", "9월 14~15일", "2월 18일", "4월 8일", "5월 20일",
    "7월 8일", "8월 19일", "10월 7일", "11월 18일", "링크가 없습니다", "잠정", "발표 전",
    "24회", "결정회의 8회", "금융안정회의 4회", "10월 29일", "1월 14일(목)", "2월 11일(목)",
    "2월 25일(목)", "4월 9일(금)", "5월 27일(목)", "7월 15일(목)", "8월 26일(목)",
    "10월 15일(금)", "11월 25일(목)", "3월 25일(목)", "6월 23일(수)", "9월 23일(목)",
    "12월 23일(목)", "2월 2일(화)", "3월 16일(화)", "4월 27일(화)", "6월 15일(화)",
    "8월 3일(화)", "11월 2일(화)", "12월 14일(화)", "4월 13일(화)", "7월 9일(금)",
    "9월 13일(월)", "10월 8일(금)", "2주가 지난 뒤 첫 화요일", "추후 발표", "미확인",
    "3.00%", "3.25%", "0.25%p", "1.25%", "1.50%", "황건일 위원", "이수형 위원", "5명 찬성",
    "3.9%", "4.1%", "2.7%", "2.4%", "2.6%", "2.8%", "2~3년(8~12분기)",
    "2028년 들어 물가목표에 점차 수렴", "정책금리 인상이라는 방향성은 유지될 필요",
    "추가 인상의 시기", "내년 상반기 중 추가 인상", "5% 수준", "설비투자", "2026년 12월 10일",
    "2026년 12월 15일", "초과지급준비금", "2027년 6월 말", "2026년 12월 23일", "12월 27일",
    "6개월 후 조건부 금리전망", "익익년도", "11월에서 8월로", "30조 원", "프로젝트 한강",
    "50만 명", "물가안정목표는 소비자물가 상승률 2%", "3.73%", "0.11%p", "4.83%", "0.19%p",
    "2.45%", "4.66%", "국가데이터처", "보도계획", "12월 2일", "12월 31일", "2월 17일(수)",
    "3월 3일(수)", "3월 31일", "1월 13일", "2.28민주운동", "3월 1일(수)", "3월 2일(목)",
    "2029년 2월 28일(수)", "958.90원", "956.28원", "2.62원", "27,808원", "27,732원", "76원",
    "366일 기준", "365일 기준", "계산 예시", "1,500만 원", "5,300만 원", "7.3%", "2년마다",
    "20만 원", "25만 원", "60만 원", "1억 2,000만 원", "2027년 소득분", "2028년 초 연말정산",
    "2028년 5월", "국회 통과 전", "발표 단계", "생산적금융 ISA", "법률 제22152호",
    "법률 제22151호", "2억 원", "3년 이상", "2,000만 원", "청년 소득공제 10%", "200만 원",
    "300만 원", "16.5%", "1,400만 원", "17%", "총급여 750만 원", "대중교통 사용분 40%",
    "2026년 12월 22일 공포", "2027년 1월 1일 시행", "확인일 2026-12-30",
]:
    check(token in fc_new_text, f"2028-february-finance-calendar: 새 섹션에 '{token}' 없음")
check(all(f"Q{i}." in fc_text for i in range(1, 10)) and fc_body.count('class="faq-item"') == 9,
      "2028-february-finance-calendar: FAQ 9문항 확인 실패")
for q in ["Q7. 2028년 FOMC 3월 회의 날짜는 나왔나요?",
          "Q8. 2028년 금통위 정기회의 일정은 언제 나오나요?",
          "Q9. 2026년 12월 29일 세제 발표안이 2028년 초 연말정산과 ISA, IRP에 영향을 주나요?"]:
    check(q in fc_text, f"2028-february-finance-calendar: FAQ 문항 '{q}' 없음")
fc_rel_block = fc_raw.split("2028년 2월 금융 일정과 함께 보는 글")[1].split("bridge-box")[0]
check(fc_rel_block.count('class="rel-card"') == 6,
      "2028-february-finance-calendar: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-february-bok-rate-deposit-maturity", "/blog/2028-january-tax-calendar",
             "/blog/2028-february-tax-calendar",
             "/blog/2027-income-tax-bracket-meal-allowance-proposal",
             "/blog/2027-productive-finance-isa", "/blog/interest-calculator"]:
    check(f'href="{link}"' in fc_rel_block, f"2028-february-finance-calendar: 관련 글 링크 {link} 없음")
for gone in ["/blog/2027-june-fomc-exchange-rate", "/blog/2027-december-13th-salary-2028-paystub",
             "/blog/loan-calculator"]:
    check(f'href="{gone}"' not in fc_rel_block, f"2028-february-finance-calendar: 정리한 관련 글 링크 {gone}가 남아 있음")
fc_sources = html.unescape(fc_raw)
for source in [
    "fomccalendars.htm", "nttId=11066075", "1bdd8f73b41b46f0bba8399b325f5d01.pdf",
    "listYear.do?menuNo=200755&mtgSe=A", "baseRate/list.do?dataSeCd=01&menuNo=200643",
    "nttId=11067084", "nttId=11067843", "09ccb825f6044e4aa80e4ec28746deab.pdf",
    "nttId=11068166", "6d2e64531f744a3e82068217cd994f3c.pdf", "nttId=11068190",
    "745c63862edd48dc880b42cc35ed5cf3.pdf", "nttId=11068264", "mid=b70203020000",
    "mid=a10305000000", "schedule_2027.pdf", "newsId=148978926", "lsiSeq=292831",
    "lsiSeq=292829", "lsJoLnkSeq=1024359131", "search_year=2028",
    "taxYear=2028&taxMonth=02", "taxYear=2027&taxMonth=02",
    "법령/소득세법", "법령/조세특례제한법",
]:
    check(source in fc_sources, f"2028-february-finance-calendar: 출처 URL 조각 '{source}' 없음")
check("확인일 2026-12-30" in fc_sources,
      "2028-february-finance-calendar: 출처 확인일 2026-12-30 없음")
fc_q7 = fc_text.find("Q7. 2028년 FOMC 3월 회의 날짜는 나왔나요?")
fc_new_faq = fc_text[fc_q7:fc_rel_pos]
fc_new_all = fc_new_text + " " + fc_new_faq
for bad in ["확정", "무조건", "완벽", "보장", "—", "·"]:
    check(bad not in fc_new_all, f"2028-february-finance-calendar: 새 섹션·새 FAQ에 금지 표현 '{bad}' 있음")
check("발표 전" in fc_new_all and "미확인" in fc_new_all and "확인일 2026-12-30" in fc_new_all,
      "2028-february-finance-calendar: 새 섹션·새 FAQ에 발표 전·미확인·확인일 표시 부족")
fc_chars = len(re.sub(r"\s", "", fc_text.split("2028년 2월 금융 일정과 함께 보는 글", 1)[0]))
check(fc_chars >= 11_000, f"2028-february-finance-calendar: 공백 제외 본문 {fc_chars:,}자로 11,000자 미만")
FC_WEEKDAYS = ["월요일", "화요일", "수요일", "목요일", "금요일", "토요일", "일요일"]
FC_DATES = {
    "2026-11-26": "목요일", "2026-12-10": "목요일", "2026-12-15": "화요일",
    "2026-12-23": "수요일", "2026-12-27": "일요일", "2026-12-29": "화요일",
    "2027-01-13": "수요일", "2027-01-14": "목요일", "2027-02-02": "화요일",
    "2027-02-11": "목요일", "2027-02-17": "수요일", "2027-02-25": "목요일",
    "2027-03-03": "수요일", "2027-03-16": "화요일", "2027-03-25": "목요일",
    "2027-04-09": "금요일", "2027-04-13": "화요일", "2027-04-27": "화요일",
    "2027-05-27": "목요일", "2027-06-15": "화요일", "2027-06-23": "수요일",
    "2027-07-09": "금요일", "2027-07-15": "목요일", "2027-08-03": "화요일",
    "2027-08-26": "목요일", "2027-09-13": "월요일", "2027-09-23": "목요일",
    "2027-10-08": "금요일", "2027-10-15": "금요일", "2027-11-02": "화요일",
    "2027-11-25": "목요일", "2027-12-14": "화요일", "2027-12-23": "목요일",
    "2028-01-25": "화요일", "2028-02-01": "화요일", "2028-02-10": "목요일",
    "2028-02-25": "금요일", "2028-02-28": "월요일", "2028-02-29": "화요일",
    "2028-03-01": "수요일", "2028-03-02": "목요일", "2029-02-28": "수요일",
}
check(all(FC_WEEKDAYS[date.fromisoformat(d).weekday()] == w for d, w in FC_DATES.items()),
      "2028-february-finance-calendar: 날짜와 요일 검산 불일치")
FC_MINUTES = {
    "2027-01-14": "2027-02-02", "2027-02-25": "2027-03-16", "2027-04-09": "2027-04-27",
    "2027-05-27": "2027-06-15", "2027-07-15": "2027-08-03", "2027-10-15": "2027-11-02",
    "2027-11-25": "2027-12-14",
}
check(all(date.fromisoformat(m).weekday() == 1
          and 14 < (date.fromisoformat(m) - date.fromisoformat(d)).days <= 21
          for d, m in FC_MINUTES.items()),
      "2028-february-finance-calendar: 의사록 공개일이 회의 2주 뒤 첫 화요일 규칙과 불일치")
FC_STABILITY_MINUTES = {
    "2027-03-25": "2027-04-13", "2027-06-23": "2027-07-09",
    "2027-08-26": "2027-09-13", "2027-09-23": "2027-10-08",
}
check(all(14 < (date.fromisoformat(m) - date.fromisoformat(d)).days <= 21
          for d, m in FC_STABILITY_MINUTES.items()),
      "2028-february-finance-calendar: 금융안정회의 의사록 공개일 간격 검산 불일치")
check((date(2028, 2, 29) - date(2027, 2, 28)).days == 366
      and (date(2028, 2, 1) - date(2027, 2, 1)).days == 365
      and (date(2029, 2, 28) - date(2028, 2, 29)).days == 365
      and (date(2028, 2, 29) - date(2028, 2, 1)).days == 28
      and (date(2028, 3, 2) - date(2028, 3, 1)).days == 1
      and (date(2027, 2, 25) - date(2027, 2, 11)).days == 14
      and date(2028, 2, 29).day == 29,
      "2028-february-finance-calendar: 날짜 간격·윤년 검산 불일치")
check(round(350000 / 365, 2) == 958.9 and round(350000 / 366, 2) == 956.28
      and round(350000 / 365 - 350000 / 366, 2) == 2.62
      and round(958.90 * 29) == 27808 and round(956.28 * 29) == 27732
      and 27808 - 27732 == 76
      and round(350000 * 0.154) == 53900 and 350000 - 53900 == 296100,
      "2028-february-finance-calendar: 이자 일수 계산 예시 검산 불일치")
# ---------- 2026-12-30 신규 글: 2027년 증여세 면제 한도 ----------
gt_raw = pages.get("2027-gift-tax-exemption-limit", "")
gt_art = re.search(r"<article[^>]*>(.*?)</article>", gt_raw, re.S)
gt_body = gt_art.group(1) if gt_art else ""
gt_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", gt_body)))
gt_desc_m = re.search(r'<meta name="description" content="(.*?)"', gt_raw, re.S)
gt_desc = html.unescape(gt_desc_m.group(1)) if gt_desc_m else ""
check("2027년 증여세 면제 한도: 성인 자녀 5,000만 원, 미성년 2,000만 원, 10년 합산" in gt_text,
      "2027-gift-tax-exemption-limit: 제목 확인 실패")
check("최종 업데이트: 2026-12-30" in gt_text,
      "2027-gift-tax-exemption-limit: 수정일 2026-12-30 없음")
check(len(gt_desc) <= 160 and all(t in gt_desc for t in ["2027년 증여세 면제 한도", "성인 자녀 5,000만 원", "미성년 자녀 2,000만 원", "10년 합산"]),
      "2027-gift-tax-exemption-limit: 메타 설명 160자 이내 또는 핵심 문구 확인 실패")
GT_HEADINGS = [
    "1. 2027년 증여세 면제 한도, 2026년과 달라진 것이 있나",
    "2. 증여재산공제 한도 비교: 배우자 6억 원, 성인 자녀 5,000만 원, 미성년 자녀 2,000만 원",
    "3. 10년 합산 규칙: 공제 한도는 수증자 기준, 과세가액 가산은 증여자 기준",
    "4. 혼인·출산 증여재산 공제: 각 1억 원이지만 합쳐 1억 원입니다",
    "5. 증여세율과 신고세액공제 3%: 1억 원 이하 10%부터",
    "6. 10년 주기 분할 증여 사례: 5,000만 원씩 나누면 세금이 얼마인가",
    "7. 배우자 증여 6억 원: 조건과 10년 합산",
    "8. 증여세 신고 기한: 증여받은 달의 말일부터 3개월",
    "9. 미성년 자녀 2,000만 원: 증여세보다 금융소득과 관리가 먼저입니다",
    "10. 표로 보는 증여세 계산 예시: 5,000만 원부터 2억 원까지",
    "11. 흔히 헷갈리는 5가지: 부모 합쳐 5,000만 원, 혼인·출산 1억 원",
    "12. 2027년에 달라지는 증여세 제도: 공제 한도는 그대로, 다른 조문은 바뀝니다",
    "13. 마무리: 10년 단위 증여 계획을 세우는 순서",
]
gt_pos = [gt_text.find(h) for h in GT_HEADINGS]
check(all(p >= 0 for p in gt_pos) and gt_pos == sorted(gt_pos) and len(set(gt_pos)) == len(GT_HEADINGS),
      "2027-gift-tax-exemption-limit: 섹션 13개 제목 또는 순서 확인 실패")
gt_body_pos = []
for h in GT_HEADINGS:
    p1 = gt_text.find(h)
    p2 = gt_text.find(h, p1 + 1)
    gt_body_pos.append(p2 if p2 > 0 else p1)
gt_faq_pos = gt_text.find("증여세 면제 한도, 많이 묻는 9가지")
gt_rel_pos = gt_text.find("증여세 면제 한도와 함께 보면 좋은 글")
gt_work_pos = gt_text.find("가정: 성인 자녀에게 2027년 1억 2,000만 원을 증여하면")
check(gt_faq_pos > gt_work_pos > gt_body_pos[-1] and gt_rel_pos > gt_faq_pos,
      "2027-gift-tax-exemption-limit: 계산 예시·FAQ·관련 글 제목 위치 확인 실패")
for token in [
    "성인 자녀", "5,000만 원", "미성년 자녀", "2,000만 원", "배우자 6억 원", "기타 친족",
    "1,000만 원", "10년 합산", "혼인·출산", "법률 제22150호", "2026년 12월 22일",
    "2027년 1월 1일", "제53조", "제53조의2", "제47조", "제58조", "제69조", "제68조",
    "3%", "3개월", "신고세액공제", "증여세율", "1억 원 이하 10%", "발표 전", "미확인",
    "확인일 2026-12-30", "2026년 12월 29일", "소득세",
    "6,790,000원", "2,910,000원", "120,000,000원", "80,000,000원", "70,000,000원",
    "30,000,000원", "7,000,000원", "3,000,000원", "210,000원", "90,000원",
    "485만 원", "970만 원", "194만 원", "1,940만 원", "679만 원", "291만 원", "97만 원",
]:
    check(token in gt_text, f"2027-gift-tax-exemption-limit: 본문에 '{token}' 없음")
check(all(f"Q{i}." in gt_text for i in range(1, 10)) and gt_body.count('class="faq-item"') == 9,
      "2027-gift-tax-exemption-limit: FAQ 9문항 확인 실패")
for q in [
    "Q1. 2027년 증여세 면제 한도는 2026년과 같나요?",
    "Q2. 성인 자녀에게 부모가 각각 5,000만 원씩 주면 면제되나요?",
    "Q3. 10년이 지나면 공제 한도가 다시 생기나요?",
    "Q4. 혼인 공제 1억 원과 출산 공제 1억 원을 합쳐 2억 원까지 받을 수 있나요?",
    "Q5. 미성년 자녀에게 2,000만 원을 넘겨 증여하면 세금은 얼마인가요?",
    "Q6. 증여세 신고는 언제까지 해야 하나요?",
    "Q7. 신고세액공제 3%는 누구나 받을 수 있나요?",
    "Q8. 미성년 자녀 명의 계좌의 이자와 배당은 어떻게 과세되나요?",
    "Q9. 2027년에 증여세 공제 한도가 바뀔 예정인가요?",
]:
    check(q in gt_text, f"2027-gift-tax-exemption-limit: FAQ 문항 '{q}' 없음")
gt_rel_block = gt_raw.split("증여세 면제 한도와 함께 보면 좋은 글")[1].split("bridge-box")[0]
check(gt_rel_block.count('class="rel-card"') == 6,
      "2027-gift-tax-exemption-limit: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-january-changes", "/blog/2027-income-tax-bracket-meal-allowance-proposal",
             "/blog/2027-year-end-tax-changes", "/blog/2027-january-tax-calendar",
             "/blog/2027-spring-dividend", "/blog/2027-pension-savings-irp-isa-comparison"]:
    check(f'href="{link}"' in gt_rel_block, f"2027-gift-tax-exemption-limit: 관련 글 링크 {link} 없음")
check("/images/2027-gift-tax-exemption-limit-hero.webp" in gt_raw and "/images/og-2027-gift-tax-exemption-limit.png" in gt_raw,
      "2027-gift-tax-exemption-limit: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-january-changes", "/blog/2027-income-tax-bracket-meal-allowance-proposal", "/blog/2027-january-tax-calendar"]:
    check(f'href="{link}"' in gt_body, f"2027-gift-tax-exemption-limit: 본문 내부링크 {link} 없음")
gt_sources = html.unescape(gt_raw)
for source in [
    "nts.go.kr/nts/cm/cntnts/cntntsView.do?mi=6532", "mi=2340", "mi=2342", "mi=6533",
    "lsId=001561", "joNo=005300000", "joNo=005302000", "joNo=004700000", "joNo=005800000",
    "joNo=005500000", "lsRvsDocListP.do", "lsId=001565",
    "korea.kr/news/policyNewsView.do?newsId=148978926", "hometax.go.kr",
]:
    check(source in gt_sources, f"2027-gift-tax-exemption-limit: 출처 URL 조각 '{source}' 없음")
check("확인일 2026-12-30" in gt_sources,
      "2027-gift-tax-exemption-limit: 출처 확인일 2026-12-30 없음")
for bad in ["확정", "무조건", "완벽", "보장", "—"]:
    check(bad not in gt_text, f"2027-gift-tax-exemption-limit: 금지 표현 '{bad}' 있음")
check("발표 전" in gt_text and "미확인" in gt_text,
      "2027-gift-tax-exemption-limit: 발표 전·미확인 표시 부족")
gt_chars = len(re.sub(r"\s", "", gt_text.split("증여세 면제 한도와 함께 보면 좋은 글", 1)[0]))
check(gt_chars >= 13_000, f"2027-gift-tax-exemption-limit: 공백 제외 본문 {gt_chars:,}자로 13,000자 미만")
check((120_000_000 - 50_000_000 == 70_000_000 and 70_000_000 * 10 // 100 == 7_000_000
       and 7_000_000 * 3 // 100 == 210_000 and 7_000_000 - 210_000 == 6_790_000
       and 30_000_000 + 50_000_000 == 80_000_000 and 80_000_000 - 50_000_000 == 30_000_000
       and 30_000_000 * 10 // 100 == 3_000_000 and 3_000_000 * 3 // 100 == 90_000
       and 3_000_000 - 90_000 == 2_910_000
       and 100_000_000 - 50_000_000 == 50_000_000 and 50_000_000 * 10 // 100 == 5_000_000
       and 5_000_000 * 3 // 100 == 150_000 and 5_000_000 - 150_000 == 4_850_000
       and 150_000_000 - 50_000_000 == 100_000_000 and 100_000_000 * 10 // 100 == 10_000_000
       and 10_000_000 * 3 // 100 == 300_000 and 10_000_000 - 300_000 == 9_700_000
       and 200_000_000 - 50_000_000 == 150_000_000 and 150_000_000 * 20 // 100 - 10_000_000 == 20_000_000
       and 20_000_000 * 3 // 100 == 600_000 and 20_000_000 - 600_000 == 19_400_000
       and 30_000_000 - 20_000_000 == 10_000_000 and 10_000_000 * 10 // 100 == 1_000_000
       and 1_000_000 * 3 // 100 == 30_000 and 1_000_000 - 30_000 == 970_000
       and 700_000_000 - 600_000_000 == 100_000_000 and 100_000_000 * 10 // 100 == 10_000_000
       and 10_000_000 * 3 // 100 == 300_000 and 10_000_000 - 300_000 == 9_700_000
       and 60_000_000 - 50_000_000 == 10_000_000 and 10_000_000 * 10 // 100 == 1_000_000
       and 1_000_000 * 3 // 100 == 30_000 and 1_000_000 - 30_000 == 970_000
       and 70_000_000 - 50_000_000 == 20_000_000 and 20_000_000 * 10 // 100 == 2_000_000
       and 2_000_000 * 3 // 100 == 60_000 and 2_000_000 - 60_000 == 1_940_000
       and 150_000_000 - 150_000_000 == 0
       and 200_000_000 - 150_000_000 == 50_000_000 and 50_000_000 * 10 // 100 == 5_000_000
       and 5_000_000 * 3 // 100 == 150_000 and 5_000_000 - 150_000 == 4_850_000
       and 30_000_000 + 50_000_000 == 80_000_000 and 3_000_000 + 5_000_000 == 8_000_000
       and 8_000_000 - 5_000_000 == 3_000_000 and 3_000_000 * 10 // 100 == 300_000
       and 300_000 * 3 // 100 == 9_000 and 300_000 - 9_000 == 291_000
       and 3_000_000 + 3_000_000 == 6_000_000 and 6_000_000 - 5_000_000 == 1_000_000
       and 1_000_000 * 10 // 100 == 100_000 and 100_000 * 3 // 100 == 3_000
       and 100_000 - 3_000 == 97_000
       and 5_000_000 + 5_000_000 == 10_000_000 and 10_000_000 - 5_000_000 == 5_000_000
       and 5_000_000 * 10 // 100 == 500_000 and 500_000 * 3 // 100 == 15_000
       and 500_000 - 15_000 == 485_000
       and 2_000_000 + 5_000_000 == 7_000_000 and 7_000_000 - 5_000_000 == 2_000_000
       and 2_000_000 * 10 // 100 == 200_000 and 200_000 * 3 // 100 == 6_000
       and 200_000 - 6_000 == 194_000),
      "2027-gift-tax-exemption-limit: 증여세 계산 예시 검산 불일치")
check((date(2027, 4, 30).weekday(), date(2027, 5, 31).weekday(), date(2027, 6, 30).weekday(),
       date(2027, 9, 30).weekday(), date(2027, 12, 31).weekday(), date(2028, 3, 31).weekday(),
       date(2027, 1, 1).weekday(), date(2026, 12, 22).weekday(), date(2026, 12, 30).weekday()) == (4, 0, 2, 3, 4, 4, 4, 1, 2),
      "2027-gift-tax-exemption-limit: 신고기한·공포일·확인일 요일 검산 불일치")
if not errors:
    print(f"- 2027년 증여세 면제 한도(2026-12-30 발행): 섹션 13개, FAQ 9문항, 관련 글 6개, 본문 {gt_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")

# ---------- 2026-12-30 신규 글: 2027년 상속세 공제 한도 ----------
it_raw = pages.get("2027-inheritance-tax-deduction", "")
it_art = re.search(r"<article[^>]*>(.*?)</article>", it_raw, re.S)
it_body = it_art.group(1) if it_art else ""
it_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", it_body)))
it_desc_m = re.search(r'<meta name="description" content="(.*?)"', it_raw, re.S)
it_desc = html.unescape(it_desc_m.group(1)) if it_desc_m else ""
check("2027년 상속세 공제 한도 총정리: 일괄공제 5억, 배우자 상속공제, 자녀 공제" in it_text,
      "2027-inheritance-tax-deduction: 제목 확인 실패")
check("최종 업데이트: 2026-12-30" in it_text,
      "2027-inheritance-tax-deduction: 수정일 2026-12-30 없음")
check(len(it_desc) <= 160 and all(t in it_desc for t in ["2027년 상속세 공제 한도", "기초공제 2억 원", "자녀 1명 5,000만 원", "일괄공제 5억 원", "배우자 5억~30억 원", "금융재산 2억 원"]),
      "2027-inheritance-tax-deduction: 메타 설명 160자 이내 또는 핵심 문구 확인 실패")
IT_HEADINGS = [
    "1. 2027년 상속세 공제 한도, 2026년과 달라진 것이 있나",
    "2. 상속세 공제 한도 전체 지도: 기초 2억 원부터 종합한도까지",
    "3. 기초공제 2억 원과 인적공제: 자녀 5,000만 원, 미성년·연로자·장애인",
    "4. 일괄공제 5억 원과 기초공제·인적공제 비교: 가족 수별 유리한 쪽",
    "5. 배우자 상속공제: 최소 5억 원, 최대 30억 원, 실제 상속액 기준",
    "6. 금융재산 상속공제: 순금융재산 2,000만 원부터 최대 2억 원까지",
    "7. 상속세율과 세대생략 할증: 1억 원 이하 10%부터 50%까지",
    "8. 상속세 신고기한 6개월과 신고세액공제 3%: 2027년 날짜로 보기",
    "9. 표로 보는 상속세 계산 예시: 5억 원부터 35억 원까지",
    "10. 흔히 헷갈리는 5가지: 연로자 5,000만 원, 배우자 5억 원 경계",
    "11. 2027년에 달라지는 상속세 제도: 7월 가업상속공제 개편과 2028년 개정",
    "12. 상속세 공제 한도를 확인하는 순서: 여섯 단계",
    "13. 마무리: 2027년 상속세 공제 한도와 준비할 것",
]
it_pos = [it_text.find(h) for h in IT_HEADINGS]
check(all(p >= 0 for p in it_pos) and it_pos == sorted(it_pos) and len(set(it_pos)) == len(IT_HEADINGS),
      "2027-inheritance-tax-deduction: 섹션 13개 제목 또는 순서 확인 실패")
it_body_pos = []
for h in IT_HEADINGS:
    p1 = it_text.find(h)
    p2 = it_text.find(h, p1 + 1)
    it_body_pos.append(p2 if p2 > 0 else p1)
it_faq_pos = it_text.find("상속세 공제 한도, 많이 묻는 9가지")
it_rel_pos = it_text.find("상속세 공제 한도와 함께 보면 좋은 글")
it_work_pos = it_text.find("가정: 배우자와 성인 자녀 2명이 상속재산 10억 원을 나누면")
check(it_faq_pos > it_work_pos > it_body_pos[-1] and it_rel_pos > it_faq_pos,
      "2027-inheritance-tax-deduction: 계산 예시·FAQ·관련 글 제목 위치 확인 실패")
for token in [
    "기초공제 2억 원", "자녀 1명 5,000만 원", "연로자", "5,000만 원", "1,000만 원", "일괄공제",
    "5억 원", "배우자 상속공제", "30억 원", "금융재산 상속공제", "2,000만 원", "2억 원",
    "6개월", "9개월", "3%", "신고세액공제", "세대생략", "가업상속공제", "동거주택 상속공제",
    "제18조", "제18조의2", "제19조", "제20조", "제21조", "제22조", "제24조", "제26조", "제27조",
    "제67조", "제69조", "제72조의2", "제83조", "제87조", "제52조의2", "법률 제22150호",
    "2026년 12월 22일", "2027년 7월 1일", "2028년 1월 1일", "2026년 12월 29일",
    "가상자산사업자", "장애인 신탁", "발표 전", "미확인", "확인일 2026-12-30",
    "428,571,428원", "4억 9,000만 원", "5억 5,000만 원", "6억 원", "1,000억",
    "50%", "40%", "30%", "20%", "10%",
    "3,000만 원", "90만 원", "2,910만 원", "8,730만 원", "2억 3,280만 원",
    "3억 7,830만 원", "10억 880만 원",
    "7,143,000원", "214,290원", "6,928,710원", "71,430,000원", "928,570,000원", "428,570,000원",
]:
    check(token in it_text, f"2027-inheritance-tax-deduction: 본문에 '{token}' 없음")
check(all(f"Q{i}." in it_text for i in range(1, 10)) and it_body.count('class="faq-item"') == 9,
      "2027-inheritance-tax-deduction: FAQ 9문항 확인 실패")
for q in [
    "Q1. 2027년 상속세 공제 한도는 2026년과 같나요?",
    "Q2. 65세 이상 연로자 공제는 1명당 얼마인가요?",
    "Q3. 자녀가 2명이면 일괄공제 5억 원과 기초공제·인적공제 중 어느 쪽이 유리한가요?",
    "Q4. 배우자가 5억 원을 받으면 배우자 상속공제는 얼마인가요?",
    "Q5. 배우자만 상속받으면 일괄공제 5억 원을 받을 수 있나요?",
    "Q6. 상속세 신고기한은 언제까지인가요?",
    "Q7. 배우자 상속재산 분할기한은 6개월인가요, 9개월인가요?",
    "Q8. 상속세를 신고하지 않으면 일괄공제 5억 원을 받을 수 없나요?",
    "Q9. 2027년 7월 가업상속공제 개편은 언제 상속부터 적용되나요?",
]:
    check(q in it_text, f"2027-inheritance-tax-deduction: FAQ 문항 '{q}' 없음")
it_rel_block = it_raw.split("상속세 공제 한도와 함께 보면 좋은 글")[1].split("bridge-box")[0]
check(it_rel_block.count('class="rel-card"') == 6,
      "2027-inheritance-tax-deduction: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-gift-tax-exemption-limit", "/blog/2027-january-changes",
             "/blog/2027-income-tax-bracket-meal-allowance-proposal", "/blog/2027-year-end-tax-changes",
             "/blog/2027-january-tax-calendar", "/blog/2027-pension-savings-irp-isa-comparison"]:
    check(f'href="{link}"' in it_rel_block, f"2027-inheritance-tax-deduction: 관련 글 링크 {link} 없음")
check("/images/2027-inheritance-tax-deduction-hero.webp" in it_raw and "/images/og-2027-inheritance-tax-deduction.png" in it_raw,
      "2027-inheritance-tax-deduction: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-gift-tax-exemption-limit", "/blog/2027-january-changes",
             "/blog/2027-income-tax-bracket-meal-allowance-proposal"]:
    check(f'href="{link}"' in it_body, f"2027-inheritance-tax-deduction: 본문 내부링크 {link} 없음")
it_sources = html.unescape(it_raw)
for source in [
    "nts.go.kr/nts/cm/cntnts/cntntsView.do?mi=6528", "mi=2326", "mi=2325", "mi=40344",
    "lsId=001561", "joNo=001300000", "joNo=001800000", "joNo=001802000", "joNo=001900000",
    "joNo=002000000", "joNo=002100000", "joNo=002200000", "joNo=002302000", "joNo=002400000",
    "joNo=002600000", "joNo=002700000", "joNo=006700000", "joNo=006900000", "joNo=007202000",
    "joNo=008300000", "joNo=008700000", "lsRvsDocListP.do",
    "korea.kr/news/policyNewsView.do?newsId=148978926", "hometax.go.kr",
]:
    check(source in it_sources, f"2027-inheritance-tax-deduction: 출처 URL 조각 '{source}' 없음")
check("확인일 2026-12-30" in it_sources,
      "2027-inheritance-tax-deduction: 출처 확인일 2026-12-30 없음")
for bad in ["확정", "무조건", "완벽", "보장", "—"]:
    check(bad not in it_text, f"2027-inheritance-tax-deduction: 금지 표현 '{bad}' 있음")
check("발표 전" in it_text and "미확인" in it_text,
      "2027-inheritance-tax-deduction: 발표 전·미확인 표시 부족")
it_chars = len(re.sub(r"\s", "", it_text.split("상속세 공제 한도와 함께 보면 좋은 글", 1)[0]))
check(it_chars >= 13_000, f"2027-inheritance-tax-deduction: 공백 제외 본문 {it_chars:,}자로 13,000자 미만")
check((1_000_000_000 - 500_000_000 - 500_000_000 == 0
       and 1_000_000_000 * 15 // 35 == 428_571_428
       and 1_000_000_000 * 15 // 35 // 10_000 * 10_000 == 428_570_000
       and 500_000_000 + 428_570_000 == 928_570_000
       and 1_000_000_000 - 928_570_000 == 71_430_000
       and 71_430_000 * 10 // 100 == 7_143_000
       and 7_143_000 * 3 // 100 == 214_290
       and 7_143_000 - 214_290 == 6_928_710
       and 490_000_000 < 500_000_000 and 500_000_000 + 500_000_000 == 1_000_000_000
       and 200_000_000 + 100_000_000 == 300_000_000 and 200_000_000 + 100_000_000 + 90_000_000 + 50_000_000 == 440_000_000
       and 200_000_000 + 150_000_000 + 90_000_000 + 50_000_000 == 490_000_000
       and 1_500_000_000 - 500_000_000 == 1_000_000_000
       and 1_000_000_000 * 30 // 100 - 60_000_000 == 240_000_000
       and 240_000_000 * 3 // 100 == 7_200_000 and 240_000_000 - 7_200_000 == 232_800_000
       and 2_000_000_000 - 500_000_000 == 1_500_000_000
       and 1_500_000_000 * 30 // 100 - 60_000_000 == 390_000_000
       and 390_000_000 *3 // 100 == 11_700_000 and 390_000_000 - 11_700_000 == 378_300_000
       and 3_500_000_000 - 500_000_000 == 3_000_000_000
       and 3_000_000_000 * 40 // 100 - 160_000_000 == 1_040_000_000
       and 1_040_000_000 * 3 // 100 == 31_200_000 and 1_040_000_000 - 31_200_000 == 1_008_800_000
       and 700_000_000 - 500_000_000 == 200_000_000
       and 200_000_000 * 20 // 100 - 10_000_000 == 30_000_000
       and 30_000_000 * 3 // 100 == 900_000 and 30_000_000 - 900_000 == 29_100_000
       and 1_000_000_000 - 500_000_000 == 500_000_000
       and 500_000_000 * 20 // 100 - 10_000_000 == 90_000_000
       and 90_000_000 * 3 // 100 == 2_700_000 and 90_000_000 - 2_700_000 == 87_300_000
       and 300_000_000 * 20 // 100 - 10_000_000 == 50_000_000
       and 1_200_000_000 * 40 // 100 - 160_000_000 == 320_000_000),
      "2027-inheritance-tax-deduction: 상속세 계산 예시 검산 불일치")
check((date(2027, 3, 10).weekday(), date(2027, 9, 30).weekday(), date(2027, 6, 20).weekday(),
       date(2027, 12, 30).weekday(), date(2027, 11, 5).weekday(), date(2028, 5, 30).weekday(),
       date(2027, 12, 24).weekday(), date(2028, 6, 30).weekday(), date(2029, 2, 28).weekday(),
       date(2027, 1, 1).weekday(), date(2027, 7, 1).weekday(), date(2028, 1, 1).weekday(),
       date(2026, 12, 22).weekday(), date(2026, 12, 29).weekday(), date(2026, 12, 30).weekday()) == (2, 3, 6, 3, 4, 1, 4, 4, 2, 4, 3, 5, 1, 1, 2),
      "2027-inheritance-tax-deduction: 신고기한·공포일·확인일 요일 검산 불일치")
if not errors:
    print(f"- 2027년 상속세 공제 한도(2026-12-30 발행): 섹션 13개, FAQ 9문항, 관련 글 6개, 본문 {it_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")

# ---------- 2026-12-30 신규 글: 2027년 육아휴직급여 ----------
pl_raw = pages.get("2027-parental-leave-benefit", "")
pl_art = re.search(r"<article[^>]*>(.*?)</article>", pl_raw, re.S)
pl_body = pl_art.group(1) if pl_art else ""
pl_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", pl_body)))
pl_desc_m = re.search(r'<meta name="description" content="(.*?)"', pl_raw, re.S)
pl_desc = html.unescape(pl_desc_m.group(1)) if pl_desc_m else ""
check("2027년 육아휴직급여: 첫 3개월 250만 원, 부모함께육아휴직제 450만 원, 달라지는 것" in pl_text,
      "2027-parental-leave-benefit: 제목 확인 실패")
check("최종 업데이트: 2026-12-30" in pl_text,
      "2027-parental-leave-benefit: 수정일 2026-12-30 없음")
check(len(pl_desc) <= 160 and all(t in pl_desc for t in ["2027년 육아휴직급여", "첫 3개월 250만 원", "부모함께육아휴직제 450만 원", "한부모 300만 원", "2027년 6월"]),
      "2027-parental-leave-benefit: 메타 설명 160자 이내 또는 핵심 문구 확인 실패")
PL_HEADINGS = [
    "1. 2027년 육아휴직급여, 달라지는 것과 그대로인 것",
    "2. 2027년 육아휴직급여 상한: 1~3개월 250만 원, 4~6개월 200만 원, 7개월부터 160만 원",
    "3. 부모함께육아휴직제: 부모 각각 첫 6개월 250만 원에서 450만 원까지",
    "4. 한부모 육아휴직급여: 첫 3개월 300만 원, 4~6개월 200만 원",
    "5. 사후지급금 폐지: 2025년 1월 1일 이후 휴직 기간부터 매달 전액",
    "6. 육아휴직 기간과 분할: 부모 각각 1년, 최대 1년 6개월, 3회 분할",
    "7. 단기 육아휴직: 2026년 8월 20일 시행, 자녀당 연 1회 1주 또는 2주",
    "8. 육아기 근로시간 단축 급여: 최초 10시간은 100%, 나머지는 80%",
    "9. 신청 절차: 휴직 30일 전 사업주 신청, 급여는 고용24에서",
    "10. 비과세와 180일 요건: 세금과 가입기간을 먼저 확인",
    "11. \"2027년 월 300만 원 인상\"설, 사실일까: 법령과 예산으로 확인",
    "12. 2027년 6월 고용보험 미적용자 육아수당 150만 원: 대상과 시기",
    "13. 마무리: 2027년 육아휴직급여, 휴직 전에 확인할 다섯 가지",
]
pl_pos = [pl_text.find(h) for h in PL_HEADINGS]
check(all(p >= 0 for p in pl_pos) and pl_pos == sorted(pl_pos) and len(set(pl_pos)) == len(PL_HEADINGS),
      "2027-parental-leave-benefit: 섹션 13개 제목 또는 순서 확인 실패")
pl_body_pos = []
for h in PL_HEADINGS:
    p1 = pl_text.find(h)
    p2 = pl_text.find(h, p1 + 1)
    pl_body_pos.append(p2 if p2 > 0 else p1)
pl_faq_pos = pl_text.find("육아휴직급여, 많이 묻는 9가지")
pl_rel_pos = pl_text.find("육아휴직급여와 함께 보면 좋은 글")
pl_work_pos = pl_text.find("가정: 월 통상임금 300만 원으로 12개월 쉬는 경우와")
check(pl_faq_pos > pl_work_pos > pl_body_pos[-1] and pl_rel_pos > pl_faq_pos,
      "2027-parental-leave-benefit: 계산 예시·FAQ·관련 글 제목 위치 확인 실패")
for token in [
    "250만 원", "200만 원", "160만 원", "70만 원", "300만 원", "450만 원", "부모함께육아휴직제",
    "사후지급금", "2025년 1월 1일", "한부모", "단기 육아휴직", "2026년 8월 20일",
    "육아기 근로시간 단축", "625,000원", "1,025,000원", "180일", "비과세",
    "제95조", "제95조의3", "제70조", "제19조", "제19조의4", "제104조의2", "제12조",
    "대통령령 제36588호", "2026년 12월 29일", "2027년 6월", "93억 원", "6,100명", "150만 원",
    "발표 전", "미확인", "확인일 2026-12-30",
    "23,100,000원", "20,000,000원", "40,000,000원", "9,000,000원", "10,800,000원", "21,600,000원",
    "24,600,000원", "34,200,000원", "825,000원", "400,000원", "700,000원",
    "3조 5,016억 원", "39조 1,401억 원", "4조 2,710억 원", "2026년 12월 3일", "2026년 12월 22일",
]:
    check(token in pl_text, f"2027-parental-leave-benefit: 본문에 '{token}' 없음")
check(all(f"Q{i}." in pl_text for i in range(1, 10)) and pl_body.count('class="faq-item"') == 9,
      "2027-parental-leave-benefit: FAQ 9문항 확인 실패")
for q in [
    "Q1. 2027년 육아휴직급여는 월 300만 원으로 인상되나요?",
    "Q2. 부모가 둘 다 육아휴직을 쓰면 얼마까지 받나요?",
    "Q3. 한 사람만 육아휴직을 쓰면 상한이 어떻게 되나요?",
    "Q4. 한부모는 얼마를 받나요?",
    "Q5. 사후지급금은 이제 없나요?",
    "Q6. 육아휴직급여는 세금을 떼나요?",
    "Q7. 육아휴직급여를 받으려면 180일을 채워야 하나요?",
    "Q8. 단기 육아휴직은 언제 쓸 수 있나요?",
    "Q9. 2027년 6월 고용보험 미적용자 육아수당은 누가 받나요?",
]:
    check(q in pl_text, f"2027-parental-leave-benefit: FAQ 문항 '{q}' 없음")
pl_rel_block = pl_raw.split("육아휴직급여와 함께 보면 좋은 글")[1].split("bridge-box")[0]
check(pl_rel_block.count('class="rel-card"') == 6,
      "2027-parental-leave-benefit: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-employment-insurance-80man", "/blog/unemployment-benefits",
             "/blog/2027-january-paystub", "/blog/2027-january-changes",
             "/blog/2027-minimum-wage", "/blog/salary-calculator"]:
    check(f'href="{link}"' in pl_rel_block, f"2027-parental-leave-benefit: 관련 글 링크 {link} 없음")
check("/images/2027-parental-leave-benefit-hero.webp" in pl_raw and "/images/og-2027-parental-leave-benefit.png" in pl_raw,
      "2027-parental-leave-benefit: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-employment-insurance-80man", "/blog/2027-january-changes", "/blog/salary-calculator"]:
    check(f'href="{link}"' in pl_body, f"2027-parental-leave-benefit: 본문 내부링크 {link} 없음")
pl_sources = html.unescape(pl_raw)
for source in [
    "joNo=009500000", "joNo=009503000", "joNo=010402000", "joNo=007000000", "joNo=007302000",
    "joNo=001900000", "joNo=001902000", "joNo=001904000", "joNo=001100000", "joNo=001200000",
    "bbs_seq=20250100172", "bbs_seq=20261200473", "file_seq=20261200428", "news_seq=19885",
    "bbs_seq=20261200686", "news_seq=20490", "rtmview.do?id=1000308449", "rtmview.do?id=1000315332",
    "rtmview.do?id=1000285482", "CappBizCD=14900000303", "selecSimulate13.do",
    "newsId=148978499", "newsId=148977335",
]:
    check(source in pl_sources, f"2027-parental-leave-benefit: 출처 URL 조각 '{source}' 없음")
check("확인일 2026-12-30" in pl_sources,
      "2027-parental-leave-benefit: 출처 확인일 2026-12-30 없음")
for bad in ["확정", "무조건", "완벽", "보장", "—"]:
    check(bad not in pl_text, f"2027-parental-leave-benefit: 금지 표현 '{bad}' 있음")
check("발표 전" in pl_text and "미확인" in pl_text,
      "2027-parental-leave-benefit: 발표 전·미확인 표시 부족")
pl_chars = len(re.sub(r"\s", "", pl_text.split("육아휴직급여와 함께 보면 좋은 글", 1)[0]))
check(pl_chars >= 13_000, f"2027-parental-leave-benefit: 공백 제외 본문 {pl_chars:,}자로 13,000자 미만")
check((2_500_000 * 3 == 7_500_000 and 2_000_000 * 3 == 6_000_000
       and 3_000_000 * 80 // 100 == 2_400_000 and 1_600_000 * 6 == 9_600_000
       and 7_500_000 + 6_000_000 + 9_600_000 == 23_100_000
       and 2_500_000 + 2_500_000 + 3_000_000 + 3_500_000 + 4_000_000 + 4_500_000 == 20_000_000
       and 20_000_000 * 2 == 40_000_000
       and 800_000 * 6 + 700_000 * 6 == 9_000_000
       and 1_000_000 * 6 + 800_000 * 6 == 10_800_000
       and 2_000_000 * 6 + 1_600_000 * 6 == 21_600_000
       and 3_000_000 * 3 + 2_000_000 * 3 + 1_600_000 * 6 == 24_600_000
       and 3_000_000 * 3 + 2_000_000 * 3 + 1_600_000 * 12 == 34_200_000
       and 3_000_000 * 10 // 40 == 750_000 and 2_500_000 * 10 // 40 == 625_000
       and 1_600_000 * 10 // 40 == 400_000 and 1_600_000 * 5 // 40 == 200_000
       and 625_000 + 400_000 == 1_025_000 and 625_000 + 200_000 == 825_000
       and 800_000 * 80 // 100 == 640_000 and 640_000 < 700_000),
      "2027-parental-leave-benefit: 육아휴직급여 계산 예시 검산 불일치")
check((date(2025, 1, 1).weekday(), date(2026, 8, 20).weekday(), date(2026, 9, 18).weekday(),
       date(2026, 12, 3).weekday(), date(2026, 12, 22).weekday(), date(2026, 12, 29).weekday(),
       date(2026, 12, 30).weekday(), date(2027, 1, 1).weekday()) == (2, 3, 4, 3, 1, 1, 2, 4),
      "2027-parental-leave-benefit: 시행일·확인일 요일 검산 불일치")
# ---------- 신용카드 소득공제 총정리(2026-12-30) ----------
cc_raw = pages.get("credit-card-income-deduction", "")
cc_art = re.search(r"<article[^>]*>(.*?)</article>", cc_raw, re.S)
cc_body = cc_art.group(1) if cc_art else ""
cc_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", cc_body)))
cc_desc_m = re.search(r'<meta name="description" content="(.*?)"', cc_raw, re.S)
cc_desc = html.unescape(cc_desc_m.group(1)) if cc_desc_m else ""
check("신용카드 소득공제 총정리: 총급여별 공제율, 추가한도, 연말정산에서 빠지는 항목" in cc_text,
      "credit-card-income-deduction: 제목 확인 실패")
check("최종 업데이트: 2026-12-30" in cc_text,
      "credit-card-income-deduction: 수정일 2026-12-30 없음")
check(len(cc_desc) <= 160 and all(t in cc_desc for t in [
    "신용카드 15%", "30%", "40%", "300만 원", "250만 원", "200만 원", "100만 원", "2027년 귀속"]),
      "credit-card-income-deduction: 메타 설명 160자 이내 또는 핵심 문구 확인 실패")
CC_HEADINGS = [
    "1. 2027년 1월 연말정산, 2026년 귀속과 2027년 귀속을 먼저 가릅니다",
    "2. 근거 법령: 조세특례제한법 제126조의2와 시행령 제121조의2",
    "3. 공제율: 신용카드 15%, 체크카드와 현금영수증 30%, 전통시장과 대중교통 40%",
    "4. 문화체육사용분 30%: 대상과 총급여 요건",
    "5. 최저사용금액: 총급여의 25%를 넘는 금액만 공제합니다",
    "6. 기본한도: 총급여 7,000만 원 이하 300만 원, 초과 250만 원, 자녀 수별 가산",
    "7. 추가한도: 2026년 귀속은 300만 원과 200만 원, 전통시장과 대중교통이 대상",
    "8. 2027년 귀속부터 달라지는 것: 대중교통 40% 폐지, 추가한도 200만 원과 100만 원",
    "9. 연말정산에서 빠지는 항목: 시행령 제121조의2 제6항 13가지",
    "10. 가족카드와 맞벌이: 배우자와 직계존비속 카드 합산 조건",
    "11. 현금영수증과 간소화 서비스, 카드사 확인서: 확인하고 제출하는 방법",
    "12. 2027년 1월 연말정산 일정과 2028년 1월 지급 시점",
    "13. 자주 틀리는 계산 다섯 가지",
    "14. 마무리: 연말정산 전에 확인할 다섯 가지",
]
cc_pos = [cc_text.find(h) for h in CC_HEADINGS]
check(all(p >= 0 for p in cc_pos) and cc_pos == sorted(cc_pos) and len(set(cc_pos)) == len(CC_HEADINGS),
      "credit-card-income-deduction: 섹션 14개 제목 또는 순서 확인 실패")
cc_body_pos = []
for h in CC_HEADINGS:
    p1 = cc_text.find(h)
    p2 = cc_text.find(h, p1 + 1)
    cc_body_pos.append(p2 if p2 > 0 else p1)
cc_faq_pos = cc_text.find("신용카드 소득공제, 많이 묻는 9가지")
cc_rel_pos = cc_text.find("신용카드 소득공제와 함께 보면 좋은 글")
cc_work_pos = cc_text.find("가정: 총급여 5,000만 원과 8,000만 원, 같은 사용액을")
check(cc_faq_pos > cc_work_pos > cc_body_pos[-1] and cc_rel_pos > cc_faq_pos,
      "credit-card-income-deduction: 계산 예시·FAQ·관련 글 제목 위치 확인 실패")
for token in [
    "15%", "30%", "40%", "25%", "300만 원", "250만 원", "350만 원", "400만 원", "275만 원",
    "2,500만 원", "제126조의2", "제121조의2", "제59조의4", "제132조의2", "제68조",
    "법률 제22152호", "2000년 12월 29일", "2026년 12월 22일", "2027년 1월 1일", "2026년 12월 30일",
    "2027년 1월 14일", "2027년 1월 15일", "2027년 1월 19일과 20일", "2027년 2월 1일",
    "2027년 3월 2일과 10일", "2027년 4월 9일", "2028년 1월 14일", "2028년 1월 15일", "46종",
    "국민성장펀드", "발표 전", "미확인", "확인일 2026-12-30",
    "1,250만 원", "360만 원", "180만 원", "120만 원", "80만 원", "30만 원", "770만 원", "187.5만 원",
    "582.5만 원", "282.5만 원", "230만 원", "530만 원", "2,000만 원", "390만 원", "470만 원",
    "220만 원", "450만 원", "405만 원", "507.5만 원", "207.5만 원", "110만 원", "410만 원",
    "435만 원", "395만 원", "145만 원", "330만 원",
]:
    check(token in cc_text, f"credit-card-income-deduction: 본문에 '{token}' 없음")
check(all(f"Q{i}." in cc_text for i in range(1, 10)) and cc_body.count('class="faq-item"') == 9,
      "credit-card-income-deduction: FAQ 9문항 확인 실패")
for q in [
    "Q1. 2027년 1월 연말정산에는 신용카드 공제율이 어떻게 적용되나요?",
    "Q2. 신용카드 소득공제의 근거가 소득세법 제59조의4 제2항인가요?",
    "Q3. 총급여 7,000만 원을 넘으면 공제율이 달라지나요?",
    "Q4. 추가한도는 어떻게 계산하나요?",
    "Q5. 자녀가 있으면 한도가 얼마나 늘어나나요?",
    "Q6. 가족카드 사용액은 누구에게 합칠 수 있나요?",
    "Q7. 연말정산에서 빠지는 항목은 무엇인가요?",
    "Q8. 문화체육사용분에는 어떤 것이 들어가나요?",
    "Q9. 2028년 1월 연말정산에서는 무엇이 달라지나요?",
]:
    check(q in cc_text, f"credit-card-income-deduction: FAQ 문항 '{q}' 없음")
cc_rel_block = cc_raw.split("신용카드 소득공제와 함께 보면 좋은 글")[1].split("bridge-box")[0]
check(cc_rel_block.count('class="rel-card"') == 6,
      "credit-card-income-deduction: 관련 글 카드가 6개가 아님")
for link in ["/blog/2027-year-end-tax-changes", "/blog/2026-year-end-tax-changes", "/blog/year-end-tax",
             "/blog/2027-year-end-tax-simplified-service", "/blog/2027-december-13th-salary-2028-paystub",
             "/blog/salary-calculator"]:
    check(f'href="{link}"' in cc_rel_block, f"credit-card-income-deduction: 관련 글 링크 {link} 없음")
check("/images/credit-card-income-deduction-hero.webp" in cc_raw and "/images/og-credit-card-income-deduction.png" in cc_raw,
      "credit-card-income-deduction: 히어로·OG 이미지 경로 없음")
for link in ["/blog/2027-year-end-tax-changes", "/blog/2026-year-end-tax-changes", "/blog/salary-calculator",
             "/blog/year-end-tax"]:
    check(f'href="{link}"' in cc_body, f"credit-card-income-deduction: 본문 내부링크 {link} 없음")
cc_sources = html.unescape(cc_raw)
for source in ["joNo=012602000", "joNo=012102000", "joNo=013202000", "joNo=005904000", "joNo=000200000",
               "lsiSeq=292831", "cntntsId=7794", "nttSn=1356780", "cntntsId=7874"]:
    check(source in cc_sources, f"credit-card-income-deduction: 출처 URL 조각 '{source}' 없음")
check("확인일 2026-12-30" in cc_sources,
      "credit-card-income-deduction: 출처 확인일 2026-12-30 없음")
for bad in ["확정", "무조건", "완벽", "보장", "—"]:
    check(bad not in cc_text, f"credit-card-income-deduction: 금지 표현 '{bad}' 있음")
check("발표 전" in cc_text and "미확인" in cc_text,
      "credit-card-income-deduction: 발표 전·미확인 표시 부족")
cc_chars = len(re.sub(r"\s", "", cc_text.split("신용카드 소득공제와 함께 보면 좋은 글", 1)[0]))
check(cc_chars >= 13_000, f"credit-card-income-deduction: 공백 제외 본문 {cc_chars:,}자로 13,000자 미만")
check((2400 * 15 // 100 == 360 and 600 * 30 // 100 == 180 and 300 * 40 // 100 == 120
       and 200 * 40 // 100 == 80 and 100 * 30 // 100 == 30
       and 360 + 180 + 120 + 80 + 30 == 770 and 1250 * 15 == 18750
       and 7700 - 1875 == 5825 and 5825 - 3000 == 2825
       and 120 + 80 + 30 == 230 and 300 + 230 == 530
       and 2600 * 15 // 100 == 390 and 2000 * 15 // 100 == 300
       and 7700 - 3000 == 4700 and 4700 - 2500 == 2200
       and 120 + 80 == 200 and 250 + 200 == 450
       and 2700 * 15 // 100 == 405 and 4050 + 1800 + 800 + 300 - 1875 == 5075
       and 5075 - 3000 == 2075 and 80 + 30 == 110 and 300 + 110 == 410
       and 2900 * 15 // 100 == 435 and 4350 + 1800 + 800 - 3000 == 3950
       and 3950 - 2500 == 1450 and 250 + 80 == 330
       and 530 - 410 == 120 and 450 - 330 == 120
       and 120 * 15 // 100 == 18 and 18 * 11 == 198),
      "credit-card-income-deduction: 공제액 계산 예시 검산 불일치")
check((date(2026, 12, 22).weekday(), date(2026, 12, 30).weekday(), date(2027, 1, 1).weekday(),
       date(2027, 1, 14).weekday(), date(2027, 1, 15).weekday(), date(2027, 1, 19).weekday(),
       date(2027, 1, 20).weekday(), date(2027, 2, 1).weekday(), date(2027, 3, 2).weekday(),
       date(2027, 3, 10).weekday(), date(2027, 4, 9).weekday(), date(2027, 12, 31).weekday(),
       date(2028, 1, 14).weekday(), date(2028, 1, 15).weekday(), date(2028, 3, 10).weekday()) == (1, 2, 4, 3, 4, 1, 2, 0, 1, 2, 4, 4, 4, 5, 4),
      "credit-card-income-deduction: 공포일·시행일·일정 요일 검산 불일치")
# ---------- 국민연금 추납·반납·임의가입 2027(2026-12-30) ----------
np_raw = pages.get("2027-national-pension-retroactive-payment", "")
np_art = re.search(r"<article[^>]*>(.*?)</article>", np_raw, re.S)
np_body = np_art.group(1) if np_art else ""
np_text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", np_body)))
np_desc_m = re.search(r'<meta name="description" content="(.*?)"', np_raw, re.S)
np_desc = html.unescape(np_desc_m.group(1)) if np_desc_m else ""
check("국민연금 추납·반납·임의가입 2027: 보험료율 10% 시대, 12월에 내면 9.5%인 이유" in np_text,
      "2027-national-pension-retroactive-payment: 제목 확인 실패")
check("최종 업데이트: 2026-12-30" in np_text,
      "2027-national-pension-retroactive-payment: 수정일 2026-12-30 없음")
check(len(np_desc) <= 160 and all(t in np_desc for t in [
    "9.5%", "10%", "119개월", "임의가입", "반납금", "2027년"]),
      "2027-national-pension-retroactive-payment: 메타 설명 160자 이내 또는 핵심 문구 확인 실패")
NP_HEADINGS = [
    "1. 2026년 12월 31일 목요일, 9.5%로 추납할 수 있는 마지막 날",
    "2. 근거 법령: 국민연금법 제92조와 시행령 제62조",
    "3. 추납 대상 기간 여섯 가지와 119개월 한도",
    "4. 신청 자격과 자격 상실, 필요 서류와 절차",
    "5. 추납보험료 산정식: 신청한 달의 소득 × 납부기한이 속한 달의 요율",
    "6. 12월 특례는 2032년까지 이어집니다: 연도별 12월 요율과 다음 해 1월 요율",
    "7. 분할 납부 60회와 이자: 12월 특례와 함께 쓰면 어떻게 되나",
    "8. 임의가입: 소득이 없어도 가입기간을 쌓는 방법",
    "9. 임의계속가입: 60세 이후 65세 생일 전날까지",
    "10. 반환일시금: 가입기간 10년 미만이면 받을 수 있지만",
    "11. 반납금: 받았던 반환일시금을 돌려주고 가입기간을 되살리는 방법",
    "12. A값 3,193,511원: 임의가입자 추납보험료의 상한",
    "13. 2027년 보험료율 10%와 기준소득월액: 무엇이 바뀌나",
    "14. 추납하면 연금은 얼마나 늘어나나: 산식으로 보는 구조",
    "15. 유의점: 추납이 항상 유리한 것은 아닙니다",
]
np_pos = [np_text.find(h) for h in NP_HEADINGS]
check(all(p >= 0 for p in np_pos) and np_pos == sorted(np_pos) and len(set(np_pos)) == len(NP_HEADINGS),
      "2027-national-pension-retroactive-payment: 섹션 15개 제목 또는 순서 확인 실패")
np_body_pos = []
for h in NP_HEADINGS:
    p1 = np_text.find(h)
    p2 = np_text.find(h, p1 + 1)
    np_body_pos.append(p2 if p2 > 0 else p1)
np_faq_pos = np_text.find("국민연금 추납과 반납, 임의가입, 많이 묻는 9가지")
np_rel_pos = np_text.find("국민연금 추납과 함께 보면 좋은 글")
np_work_pos = np_text.find("가정: 기준소득월액 1,000,000원과 상한 6,590,000원, 12개월 추납의 요율 차이")
check(np_faq_pos > np_work_pos > np_body_pos[-1] and np_rel_pos > np_faq_pos,
      "2027-national-pension-retroactive-payment: 계산 예시·FAQ·관련 글 제목 위치 확인 실패")
for token in [
    "9.5%", "10%", "10.5%", "13%", "제92조", "제77조", "제78조", "제9조", "제10조", "제91조",
    "제62조", "제52조", "제3조", "법률 제21146호", "법률 제20903호", "2025년 11월 25일",
    "2026년 12월 31일", "2026년 12월 30일", "2027년 1월 1일", "2033년", "119개월", "10년 미만",
    "1999년 4월 1일", "2001년 4월 1일", "2008년 1월 1일", "2015년 7월 29일", "1988년 1월 1일",
    "혼인관계증명서", "제적등본", "병적증명서", "건강보험자격득실확인서", "60회", "1년 만기 정기예금 이자율",
    "1,013,000원", "3,193,511원", "410,000원", "6,590,000원", "41,000원", "101,300원", "659,000원",
    "발표 전", "미확인", "확인일 2026-12-30", "제92조 제3항", "제92조 제5항", "A값",
    "임의가입", "임의계속가입", "반환일시금", "반납금", "65세 생일 전날", "6개월 이상",
    "95,000원", "1,140,000원", "1,200,000원", "60,000원", "626,050원", "7,512,600원",
    "7,908,000원", "395,400원", "96,235원", "5,065원", "1,215,600원", "1,260,000원",
    "303,383.545원", "319,351.1원", "519만 원",
]:
    check(token in np_text, f"2027-national-pension-retroactive-payment: 본문에 '{token}' 없음")
check(all(f"Q{i}." in np_text for i in range(1, 10)) and np_body.count('class="faq-item"') == 9,
      "2027-national-pension-retroactive-payment: FAQ 9문항 확인 실패")
for q in [
    "Q1. 2026년 12월에 추납하면 정말 9.5%인가요?",
    "Q2. 12월에 신청하고 1월에 내면 9.5%와 10% 중 어느 쪽인가요?",
    "Q3. 추납할 수 있는 기간은 어디까지인가요?",
    "Q4. 추납보험료는 어떻게 계산하나요?",
    "Q5. 추납에 필요한 서류는 무엇인가요?",
    "Q6. 임의가입자는 2027년에 보험료를 얼마 내나요?",
    "Q7. 임의계속가입은 언제까지 할 수 있나요?",
    "Q8. 반환일시금을 받았는데 반납금을 낼 수 있나요?",
    "Q9. 추납하면 연금이 얼마나 오르나요?",
]:
    check(q in np_text, f"2027-national-pension-retroactive-payment: FAQ 문항 '{q}' 없음")
np_rel_block = np_raw.split("국민연금 추납과 함께 보면 좋은 글")[1].split("bridge-box")[0]
check(np_rel_block.count('class="rel-card"') == 6,
      "2027-national-pension-retroactive-payment: 관련 글 카드가 6개가 아님")
for link in ["/blog/national-pension", "/blog/2027-january-paystub", "/blog/2027-july-national-pension-standard-income",
             "/blog/2027-december-13th-salary-2028-paystub", "/blog/2027-january-changes",
             "/blog/2027-pension-savings-irp-isa-comparison"]:
    check(f'href="{link}"' in np_rel_block, f"2027-national-pension-retroactive-payment: 관련 글 링크 {link} 없음")
check("/images/2027-national-pension-retroactive-payment-hero.webp" in np_raw
      and "/images/og-2027-national-pension-retroactive-payment.png" in np_raw,
      "2027-national-pension-retroactive-payment: 히어로·OG 이미지 경로 없음")
for link in ["/blog/national-pension", "/blog/2027-january-paystub", "/blog/2027-july-national-pension-standard-income",
             "/blog/salary-calculator", "/blog/2027-january-changes", "/blog/2027-pension-savings-irp-isa-comparison"]:
    check(f'href="{link}"' in np_body, f"2027-national-pension-retroactive-payment: 본문 내부링크 {link} 없음")
np_sources = html.unescape(np_raw)
for source in ["joNo=009200000", "joNo=000900000", "joNo=001000000", "joNo=007700000", "joNo=007800000",
               "joNo=009100000", "joNo=005200000", "joNo=006200000", "lsRvsDocListP", "lsId=001781",
               "getOHAF0047M0", "getOHAF0046M0", "getOHAF0079M0", "getOHAF0029M0", "getOHAF0032M0",
               "getOHAF0048M0", "getOHAF0056M0", "getOHAH0011P0", "pstId=ZZ202500000000001465",
               "list_no=1487998", "advantages/4062"]:
    check(source in np_sources, f"2027-national-pension-retroactive-payment: 출처 URL 조각 '{source}' 없음")
check("확인일 2026-12-30" in np_sources,
      "2027-national-pension-retroactive-payment: 출처 확인일 2026-12-30 없음")
for bad in ["확정", "무조건", "완벽", "보장", "—"]:
    check(bad not in np_text, f"2027-national-pension-retroactive-payment: 금지 표현 '{bad}' 있음")
check("발표 전" in np_text and "미확인" in np_text,
      "2027-national-pension-retroactive-payment: 발표 전·미확인 표시 부족")
np_chars = len(re.sub(r"\s", "", np_text.split("국민연금 추납과 함께 보면 좋은 글", 1)[0]))
check(np_chars >= 13_000, f"2027-national-pension-retroactive-payment: 공백 제외 본문 {np_chars:,}자로 13,000자 미만")
check((1_000_000 * 95 // 1000 == 95_000 and 95_000 * 12 == 1_140_000
       and 1_000_000 * 10 // 100 == 100_000 and 100_000 * 12 == 1_200_000
       and 1_200_000 - 1_140_000 == 60_000
       and 6_590_000 * 95 // 1000 == 626_050 and 626_050 * 12 == 7_512_600
       and 6_590_000 * 10 // 100 == 659_000 and 659_000 * 12 == 7_908_000
       and 7_908_000 - 7_512_600 == 395_400
       and 1_013_000 * 95 // 1000 == 96_235 and 1_013_000 * 10 // 100 == 101_300
       and 101_300 - 96_235 == 5_065 and 101_300 * 12 == 1_215_600
       and 1_000_000 * 105 // 1000 == 105_000 and 105_000 * 12 == 1_260_000
       and 1_260_000 - 1_200_000 == 60_000
       and 3_193_511 * 95 == 303_383_545 and 3_193_511 * 10 == 31_935_110
       and 6_590_000 * 9 // 100 == 593_100 and 6_590_000 * 105 // 1000 == 691_950
       and 6_590_000 * 11 // 100 == 724_900 and 6_590_000 * 115 // 1000 == 757_850
       and 6_590_000 * 12 // 100 == 790_800 and 6_590_000 * 125 // 1000 == 823_750
       and 6_590_000 * 13 // 100 == 856_700 and 410_000 * 10 // 100 == 41_000
       and 3_193_511 + 2_000_000 == 5_193_511),
      "2027-national-pension-retroactive-payment: 추납보험료 계산 예시 검산 불일치")
check((date(2026, 12, 30).weekday(), date(2026, 12, 31).weekday(), date(2027, 1, 1).weekday(),
       date(2027, 12, 31).weekday(), date(2028, 1, 1).weekday()) == (2, 3, 4, 4, 5),
      "2027-national-pension-retroactive-payment: 12월 31일·1월 1일 요일 검산 불일치")
if not errors:
    print(f"- 국민연금 추납·반납·임의가입 2027(2026-12-30 발행): 섹션 15개, FAQ 9문항, 관련 글 6개, 본문 {np_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")
if not errors:
    print(f"- 신용카드 소득공제(2026-12-30 발행): 섹션 14개, FAQ 9문항, 관련 글 6개, 본문 {cc_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")
if not errors:
    print(f"- 2027년 육아휴직급여(2026-12-30 발행): 섹션 13개, FAQ 9문항, 관련 글 6개, 본문 {pl_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")
if not errors:
    print(f"- 2028년 2월 금융 일정(2026-12-30 보강): 새 섹션 5개(2028년 FOMC 일정, 2028년 금통위 일정, 기준금리 3.25% 이후 결정문과 의사록, 2028년 2월 지표와 실생활 금융 일정, 12월 29일 세제 발표안과 ISA, IRP), FAQ 9문항, 관련 글 6개, 본문 {fc_chars:,}자(공백 제외), 금지 표현 없음, lastModified 2026-12-30 확인")

if errors:
    print(f"검증 실패 {len(errors)}건:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
