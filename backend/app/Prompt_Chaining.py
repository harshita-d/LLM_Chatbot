import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import logging

load_dotenv()
logging.basicConfig(
    level=logging.INFO, # Sets the threshold for tracking (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Force the model to output strict JSON
llm = ChatOpenAI(temperature=0)
json_llm = llm.bind(response_format={"type": "json_object"})

prompt_extract = ChatPromptTemplate.from_template(
    "Extract the technical specifications from the following text:\n\n{text_input}"
    )
logger.info(f"prompt_extract: {prompt_extract}")

prompt_transform = ChatPromptTemplate.from_template(
    "Transform the following specifications into a JSON object with 'cpu','memory', and 'storage' as keys:\n\n{specifications}"
    )
logger.info(f"prompt_transform: {prompt_transform}")

extraction_chain=prompt_extract | llm | StrOutputParser()

full_chain = (
{"specifications": extraction_chain}
| prompt_transform
| json_llm
| StrOutputParser()
)

input_text = "The new laptop model features a 3.5 GHz octa-core processor, 16GB of RAM, and a 1TB NVMe SSD."
final_result = full_chain.invoke({"text_input": input_text})
print("\n--- Final JSON Output ---")
print(final_result)