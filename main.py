from dotenv import load_dotenv
from portia import Portia,DefaultToolRegistry,  default_config

load_dotenv(override=True)


config=default_config()
portia = Portia(config=config,tools=DefaultToolRegistry(config=config))

plan = portia.plan(
    "Who is prime minister of India?",
   
)

plan_run = portia.run_plan(plan)
print(plan_run.model_dump_json(indent=2))