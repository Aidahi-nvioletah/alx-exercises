# Household monthly salaries in South Africa
# Source: South African General Household Survey (ALX Exercise)

household_salaries = [
    {"province": "Western Cape", "2018": 30164, "2019": 31863, "2020": 33647, "2021": 35329, "2022": 36919},
    {"province": "Eastern Cape", "2018": 23612, "2019": 24418, "2020": 25785, "2021": 27074, "2022": 28049},
    {"province": "Northern Cape", "2018": 27833, "2019": 29288, "2020": 30929, "2021": 32475, "2022": 33222},
    {"province": "Free State", "2018": 25974, "2019": 27897, "2020": 29459, "2021": 30932, "2022": 48532},
    {"province": "KwaZulu-Natal", "2018": 26188, "2019": 27596, "2020": 29141, "2021": 30598, "2022": 31914},
    {"province": "North West", "2018": 25522, "2019": 27621, "2020": 29168, "2021": 30626, "2022": 32500},
    {"province": "Gauteng", "2018": 31748, "2019": 33112, "2020": 34966, "2021": 36715, "2022": 38378},
    {"province": "Mpumalanga", "2018": 27321, "2019": 28283, "2020": 29867, "2021": 31360, "2022": 32963},
    {"province": "Limpopo", "2018": 30140, "2019": 31726, "2020": 33502, "2021": 35178, "2022": 36820},
]

if __name__ == "__main__":
    for row in household_salaries:
        print(f"{row['province']}: R{row['2020']} in 2020")
