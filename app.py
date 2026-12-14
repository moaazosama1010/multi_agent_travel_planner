"""Launch the Gradio interface."""
import gradio as gr
from src.config import MODEL_NAME
from src.data_loader import load_places, load_sample_guide
from src.llm_client import LLMClient
from src.orchestrator import TravelPlanner
from src.reporting import create_markdown_report, save_reports
from src.retrieval import GuideRetriever


def build_planner():
    places = load_places()
    guide = load_sample_guide()
    retriever = GuideRetriever(guide)
    return TravelPlanner(LLMClient(), places, retriever), sorted(places["city"].unique())


def main():
    planner, cities = build_planner()

    def generate(destination, budget, days, interests, pdf_file):
        try:
            from src.data_loader import read_pdf
            current_planner = planner
            if pdf_file:
                guide_text = read_pdf(pdf_file)
                if guide_text.strip():
                    current_planner = TravelPlanner(
                        planner.agents.llm, planner.places_frame, GuideRetriever(guide_text)
                    )
            result = current_planner.run(destination, float(budget), int(days), interests)
            markdown_path, json_path = save_reports(result)
            return create_markdown_report(result), str(markdown_path), str(json_path)
        except Exception as exc:
            return f"Could not create the travel plan: {exc}", None, None

    interface = gr.Interface(
        fn=generate,
        inputs=[
            gr.Dropdown(cities, value=cities[0], label="Destination"),
            gr.Number(value=900, label="Total budget (sample currency units)"),
            gr.Number(value=3, precision=0, label="Number of days"),
            gr.Textbox(value="history, local markets, outdoor activities", label="Interests"),
            gr.File(label="Optional travel guide (PDF)", file_types=[".pdf"], type="filepath"),
        ],
        outputs=[
            gr.Markdown(label="Travel plan"),
            gr.File(label="Markdown report"),
            gr.File(label="JSON result"),
        ],
        title="Multi-Agent Travel Planner",
        description=f"A role-based multi-agent workflow powered by {MODEL_NAME}. Sample costs are not live prices.",
    )
    interface.launch()


if __name__ == "__main__":
    main()
