'use client';
import SalaryCalculator from '../../_components/SalaryCalculator';
import SeveranceCalculator from '../../_components/SeveranceCalculator';
import LoanCalculator from '../../_components/LoanCalculator';
import InterestCalculator from '../../_components/InterestCalculator';
import AcqTaxCalculator from '../../_components/AcqTaxCalculator';
import PropTaxCalculator from '../../_components/PropTaxCalculator';
import CarTaxCalculator from '../../_components/CarTaxCalculator';
import ElectricityCalculator from '../../_components/ElectricityCalculator';
import ContractPowerCalculator from '../../_components/ContractPowerCalculator';
import EvChargingCalculator from '../../_components/EvChargingCalculator';
import DccCalculator from '../../_components/DccCalculator';

// 임베드 슬러그 → 기존 계산기 컴포넌트. 계산기 컴포넌트가 없는 슬러그는 매핑하지 않는다.
export const EMBED_CALCULATOR_COMPONENTS = {
  'salary-calculator': SalaryCalculator,
  'severance-pay-calculator': SeveranceCalculator,
  'loan-calculator': LoanCalculator,
  'interest-calculator': InterestCalculator,
  'acquisition-tax-calculator': AcqTaxCalculator,
  'property-tax-calculator': PropTaxCalculator,
  'car-tax-calculator': CarTaxCalculator,
  'electricity-bill': ElectricityCalculator,
  'contract-power-calculator': ContractPowerCalculator,
  'ev-charging-calculator': EvChargingCalculator,
  'dcc-calculator': DccCalculator,
};

export default function EmbedCalculator({ slug }) {
  const Component = EMBED_CALCULATOR_COMPONENTS[slug];
  return Component ? <Component /> : null;
}
