from lessons.m_2026_12_13.split_bill.bill import split_bill

def main():
    raw = input("Сколько участников: ")
    try:
        people = int(raw)
        money = split_bill(120, people)
    except ValueError as error:
        print(error)
    else:
        print(f"Доля одного участника: {money}")


if __name__ == "__main__":
    main()
