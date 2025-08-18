# Bug Reproduction: Langfuse Prompt Not Linked in LangGraph Observation

This repository provides a minimal example to demonstrate an issue where a Langfuse observation created by a `langgraph` chain is not linked to the prompt fetched via `langfuse.get_prompt()`.

The script will execute a simple graph that calls an Azure OpenAI model. Although a `CallbackHandler` is used, the resulting observation in the Langfuse UI does not show a link to the managed prompt that was used to invoke the model.

## Steps to Reproduce

### 1. Clone the Repository

Clone this repository to your local machine.

### 2. Create a Virtual Environment

It is recommended to use a virtual environment to manage dependencies.

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

Install the required Python packages from `requirements.txt`.

```bash
pip install -r requirements.txt
```

**`requirements.txt`**

```
langfuse==3.2.7
langgraph==0.6.5
langchain==0.3.27
langchain-core==0.3.74
langchain-openai==0.3.30
```

### 4. Create the Langfuse Prompt

Before running the script, you must create the corresponding prompt in your Langfuse project.

1. Navigate to your Langfuse project.
2. Go to the **Prompts** section from the sidebar.
3. Click **New Prompt**.
4. Set the **Name** to `test_prompt`.
5. Enter any text for the prompt content (e.g., `This is a test prompt.`).
6. Save the prompt.

### 5. Set Environment Variables

Create a `.env` file in the root of the project or export the following environment variables.

```env
LANGFUSE_SECRET_KEY="your_langfuse_secret_key"
LANGFUSE_PUBLIC_KEY="your_langfuse_public_key"
LANGFUSE_HOST="your_langfuse_host" # e.g., https://cloud.langfuse.com
OPENAI_API_VERSION="your_azure_openai_api_version"
AZURE_OPENAI_API_KEY="your_azure_openai_api_key"
AZURE_OPENAI_ENDPOINT="your_azure_openai_endpoint"
```

### 6. Run the Script

Execute the main script to run the LangGraph agent.

```bash
python main.py
```

## Expected Result

After the script runs, a new trace should appear in the Langfuse UI. This trace should contain a single observation for the LLM call. It is expected that this observation would be **linked to the `test_prompt`** managed in Langfuse, allowing you to see the prompt version and content directly within the observation's "Prompt" tab.

## Actual Result

A trace and a corresponding observation are successfully created in the Langfuse UI. However, the observation is **not linked** to the `test_prompt`. The prompt information within the observation is disconnected from the managed prompt used in the code.
