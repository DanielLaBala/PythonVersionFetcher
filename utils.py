number_month = {
    "1": "enero",
    "2": "febrero",
    "3": "marzo",
    "4": "abril",
    "5": "mayo",
    "6": "junio",
    "7": "julio",
    "8": "agosto",
    "9": "septiembre",
    "10": "octubre",
    "11": "noviembre",
    "12": "diciembre",
}

def number_month_to_string(number: str) -> str:
    if number in number_month:
        return number_month[number]
    else:
        return "desconocido"