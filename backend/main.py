from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from pipeline.intent import extract_intent
from pipeline.architecture import design_system
from pipeline.schema_generator import generate_schema
from pipeline.validator import validate
from pipeline.repair import repair
from pipeline.runtime import execute_app


app = FastAPI()
app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],

)


@app.get("/")
def home():

    return {
        "message": "AI App Compiler Running"
    }


@app.post("/generate")
def generate(prompt: str):

    # Stage 1
    intent = extract_intent(prompt)

    # Stage 2
    architecture = design_system(intent)

    # Stage 3
    schema = generate_schema(architecture)

    # Stage 4
    errors = validate(schema)

    # Stage 5
    if errors:
        schema = repair(schema, errors)


    # Runtime Simulation
    runtime = execute_app(schema)


    return {

        "intent": intent,

        "architecture": architecture,

        "final_schema": schema,

        "runtime_output": runtime,

        "errors": errors

    }