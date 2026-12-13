def split_bill(total, people):
    if people < 1:
        raise ValueError("Участников должно быть больше нуля")
    return total / people
