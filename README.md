# Smart Research Assistant

Type a topic into the terminal and get a short briefing. One agent writes five sections using an OpenAI-compatible model endpoint. The CLI does not browse the web or verify sources.

[Watch the recording](assets/demo.gif) · [Read the agent instructions](main.py) · [Configuration template](.env.example)

![Recorded terminal session showing the research assistant](assets/demo.gif)

<details>
<summary>View two stills from the recording</summary>

The recording demonstrates the output format. The model-generated claims in this example have not been fact-checked.

[![Beginning of the generated terminal report](docs/brief.png)](docs/brief.png)

[![End of the report with suggested next steps](docs/next-steps.png)](docs/next-steps.png)

</details>

## Try a topic

```text
Enter a topic to research: When does a database index slow down writes?
```

The prompt asks for a snapshot, five facts, three reasons the topic matters, two misconceptions and three next steps. Check important claims against primary sources.

## Run locally

Use Python 3.11 or later and an isolated virtual environment.

```bash
git clone https://github.com/zainf2327/Smart-Research-Assistant.git
cd Smart-Research-Assistant
python -m venv .venv
# macOS or Linux
source .venv/bin/activate
# Windows PowerShell users can instead run .\.venv\Scripts\Activate.ps1
python -m pip install openai-agents python-dotenv
```

Create a local `.env` file. The exact spelling matters on case-sensitive systems. If you copy the template, rename `BASE_URL` and `MODEL` to match the lowercase names read by [build_model](main.py).

```dotenv
API_KEY=<your-provider-key>
base_url=<your-provider-chat-api-base-url>
model=<your-provider-model-id>
```

```bash
python main.py
```

## Follow a run

![Illustrated flow from a topic to a structured brief](docs/flow.svg)

| Function | Responsibility |
| --- | --- |
| `build_model()` | Checks all three settings and builds the async client. |
| `build_agent()` | Defines the report structure and passes in the model. |
| `run_research()` | Awaits the agent run and returns its output. |

**Quick check without a model request** — Press Enter at the topic prompt with no text. The CLI should print `Please provide a topic.` and exit.

## License

MIT
