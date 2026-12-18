import tkinter

window = tkinter.Tk()
window.title("BMI calculator")
window.config(padx=50, pady=50)

def calculate_bmi():
    height = height_input.get()
    weight = weight_input.get()

    if weight == '' or height == '':
        result_label.config(text="Please enter both weight and height")
    else:
        try:
            bmi = float(weight) / (float(height) / 100) ** 2
            result_string = write_result(bmi)
            result_label.config(text=result_string)
        except:
            result_label.config(text="enter a vaild number")

weight_input_label = tkinter.Label(text="Enter Weight (kg)")
weight_input_label.pack()

weight_input = tkinter.Entry(width = 10)
weight_input.pack()

height_input_label = tkinter.Label(text="Enter Height (cm)")
height_input_label.pack()

height_input = tkinter.Entry(width = 10)
height_input.pack()

calculate_button = tkinter.Button(text = "calculate", command=calculate_bmi)
calculate_button.pack()

result_label = tkinter.Label()
result_label.pack()

def write_result(bmi):
    result_string = f"your BMI: {bmi}. Your are"
    if bmi <=16:
        result_string += "severely thin"
    elif bmi > 16 and bmi <=17:
        result_string += "moderately thin"
    elif bmi > 17 and bmi <=18.5:
        result_string += "mild thin"
    elif bmi > 18.5 and bmi <=25:
        result_string += "normal"
    elif bmi > 25 and bmi <=30:
        result_string += "overweight"
    elif bmi > 30 and bmi <=35:
        result_string += "obese class 1"
    elif bmi > 35 and bmi <=40:
        result_string += "obese class 2"
    else:
        result_string += "obesse class 3"
    return result_string





window.mainloop()