# app.py
import gradio as gr
from pipeline import run_pipeline

def generate(company_or_industry):
    """
    Generate the complete research report from pipeline results
    """
    if not company_or_industry or not company_or_industry.strip():
        return "Please enter a company or industry name."
    
    # Get results from pipeline
    results = run_pipeline(company_or_industry.strip())
    
    # Build the formatted output
    output = f"# 🎯 Market Research Report: {results['topic']}\n\n"
    
    # Research Summary Section
    output += "## 📊 Research Summary\n"
    if results["research"] and results["research"] != "No research found":
        output += f"{results['research']}\n\n"
    else:
        output += "No research summary available.\n\n"
    
    # AI/GenAI Use Cases Section
    output += "## 💡 AI/GenAI Use Cases\n"
    if results["use_cases"]:
        for i, uc in enumerate(results["use_cases"], 1):
            output += f"{i}. {uc}\n"
    else:
        output += "No use cases found.\n"
    output += "\n"
    
    # Dataset Links Section
    output += "## 📂 Dataset Links\n"
    if results["resources"]:
        for use_case, links in results["resources"].items():
            output += f"### {use_case}\n"
            if isinstance(links, list):
                for link in links:
                    if link and link.strip():
                        output += f"- [{link}]({link})\n"
            else:
                if links and str(links).strip():
                    link = str(links)
                    output += f"- [{link}]({link})\n"
            output += "\n"
    else:
        output += "No datasets found.\n\n"
    
    # Bonus GenAI Solutions Section
    output += "## 🚀 Bonus GenAI Solutions\n"
    if results["bonus"]:
        for idea in results["bonus"]:
            if idea and idea.strip():
                output += f"- {idea}\n"
    else:
        output += "No bonus solutions found.\n"
    
    return output

# Custom CSS for better styling
custom_css = """
.gradio-container {
    max-width: 1200px !important;
}
.markdown-text {
    font-family: 'Inter', sans-serif;
}
"""

# Create Gradio interface
with gr.Blocks(theme=gr.themes.Soft(), css=custom_css, title="AI Market Research") as demo:
    gr.Markdown(
        """
        # 🤖 Multi-Agent GenAI Market Research
        
        Enter a **Company or Industry name** and let our AI agents generate comprehensive insights, 
        use cases, datasets, and innovative solutions for you.
        
        ### How it works:
        - 🔍 **Research Agent**: Analyzes market trends and industry insights  
        - 💡 **Strategy Agent**: Identifies AI/GenAI use cases and opportunities
        - 📊 **Data Agent**: Finds relevant datasets and resources
        - 🚀 **Innovation Agent**: Proposes cutting-edge GenAI solutions
        """
    )
    
    with gr.Row():
        with gr.Column(scale=3):
            company_input = gr.Textbox(
                label="🏢 Company / Industry", 
                placeholder="e.g., Healthcare, Tesla, Retail Industry, FinTech Startups",
                info="Enter any company name or industry sector"
            )
        with gr.Column(scale=1):
            generate_btn = gr.Button(
                "🔍 Generate Report", 
                variant="primary",
                size="lg"
            )
    
    with gr.Row():
        output_display = gr.Markdown(
            label="📋 Research Report",
            value="Enter a company or industry above and click 'Generate Report' to begin the analysis."
        )
    
    # Event handlers
    generate_btn.click(
        fn=generate, 
        inputs=company_input, 
        outputs=output_display,
        show_progress=True
    )
    
    company_input.submit(
        fn=generate, 
        inputs=company_input, 
        outputs=output_display,
        show_progress=True
    )
    
    # Example inputs
    gr.Examples(
        examples=[
            ["Tesla"],
            ["Healthcare Industry"],
            ["E-commerce - Amazon"],
            ["FinTech Startups"],
            ["Renewable Energy"],
            ["Food Delivery Services"]
        ],
        inputs=company_input,
        label="💡 Try these examples:"
    )

if __name__ == "__main__":
    demo.launch(
        # server_name="0.0.0.0",
        # server_port=7860,
        # share=False,
        # show_error=True
    )