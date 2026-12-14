# Progressive slab calculation:
# 0-100 units @ ₹3.50 | 101-300 units @ ₹5.50 | Above 300 units @ ₹7.50
def electric_bill_calculator(units, fixed_charge=100.0, duty_rate=0.05):
    if units < 0:
        return "Units can't be negative"
    else:
        if units <= 100:
            energy_charge = units * 3.50
        elif units <= 300:
            energy_charge = units * 3.50 + ((units - 100) * 5.50)
        else:
            energy_charge = units * 3.50 + (200 * 5.50) + ((units - 300) * 7.50)

        electricity_duty = energy_charge * duty_rate
        total_bill = energy_charge + fixed_charge + electricity_duty

        return {
            "units": units,
            "energy_charge": round(energy_charge, 2),
            "fixed_charge": round(fixed_charge, 2),
            "electricity_duty": round(electricity_duty, 2),
            "total_bill": round(total_bill, 2),
        }


total_bill = electric_bill_calculator(560)
print(total_bill)
