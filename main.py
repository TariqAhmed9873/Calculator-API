from fastapi import FastAPI

app = FastAPI()

@app.get("/home")
async def home():
    return{
        "Message":"This is the calculator API"
    }

@app.post("/Calculator")
async def calculate(Num1: float, Num2: float, Sign: str):
    if Sign == '+':
        return{
            "Message":"The Sum of Two Number",
            "Sum is..": Num1 + Num2
        }
    elif Sign == 'x':
        return{
            "Message":"The Multiple of Two Number",
            "Muultiple is...": Num1 * Num2
        }
    elif Sign == '/':
        return{
            "Message":"The Division of two Number",
            "Division is...": Num1 / Num2
        }
    elif Sign == '-':
        return{
            "Message":"The Subtraction of Two Number",
            "Subtraction is...": Num1 - Num2
        }
    else:
        return{
            "Message":"Invalid Value"
        }