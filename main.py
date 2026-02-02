from pyscript import document

def Operation(event):
    num1 = float(document.getElementById("num1").value)
    num2 = float(document.getElementById("num2").value)

    result = (num1 + num2) / 2

    result = round(result, 2)
    document.getElementById("result").innerText = "Average: " + str(result)

    if 94 <= result and result <= 100:
        classification = "You are Bergamo I"
    elif 87 <= result and result < 94:
        classification = "You are Bergamo II"
    elif result < 87 and result >= 80:
        classification = "You are Bergamo III"
    elif result < 80 and result >= 75:
        classification = "You are Perugia I"
    elif result < 75 and result >= 65:
        classification = "You are Perugia II"
    else:
        classification = "Invalid"

    document.getElementById("result2").innerText = classification
    