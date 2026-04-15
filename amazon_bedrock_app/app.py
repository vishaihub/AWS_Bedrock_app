import os
import streamlit as st
import boto3
from google import genai
from dotenv  import load_dotenv

load_dotenv()

st.set_page_config(page_title="S3 File Uploader", page_icon="📁")
st.title("Amazon_bedrock_chatapp")

region = os.getenv("AWS_REGION","eu-north-1")
knowledge_base_id = os.getenv("KNOWLEDGE_BASE_ID")

model_arn = "arn:aws:bedrock:eu-north-1::foundation-model/amazon.nova-lite-v1:0"
bedrock = boto3.client('bedrock-agent-runtime', region_name=region)


st.write("Ask a question to your Amazon Bedrock knowledge base!")
question = st.text_input("Enter your question here:")
if st.button("Ask"):
    kb_response = bedrock.retrieve_and_generate(
    input={
        "text": question
    },
    retrieveAndGenerateConfiguration={
        "type": "KNOWLEDGE_BASE",
        "knowledgeBaseConfiguration": {
            "knowledgeBaseId": knowledge_base_id,
            "modelArn": "arn:aws:bedrock:eu-north-1::foundation-model/amazon.nova-lite-v1:0"
        }
    }
)

    answer = kb_response["output"]["text"]

    st.subheader("Answer")
    st.write(answer)