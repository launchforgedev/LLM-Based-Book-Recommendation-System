import gradio as gr
from recommendor_logics import recommend_books, books

# Data
categories = ["All"] + sorted(books["simple_categories"].unique())
tones = ["All"] + ["Happy", "Surprising", "Angry", "Suspenseful", "Sad"]

custom_css = """
body {
  font-family: 'Poppins', sans-serif;
  margin: 0; padding: 0;
  background: linear-gradient(135deg, #1a0f1f, #3a0d2f);
  color: white;
}

/* ===== Navbar ===== */
.navbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px 50px;
  background: rgba(0,0,0,0.5);
  position: sticky;
  top: 0;
  z-index: 1000;
}
.navbar-logo {
  font-size: 1.5em;
  font-weight: bold;
  color: #ff4d6d;
}
.navbar-menu {
  display: flex;
  gap: 25px;
}
.navbar-menu a {
  color: white;
  text-decoration: none;
  transition: 0.3s;
}
.navbar-menu a:hover {
  color: #ff4d6d;
}

/* ===== Hero Section ===== */
.hero {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 80px 50px;
}
.hero-text {
  max-width: 50%;
}
.hero-text h1 {
  font-size: 3em;
  font-weight: bold;
  margin-bottom: 10px;
}
.hero-text p {
  font-size: 1.1em;
  color: #ddd;
  margin-bottom: 20px;
}
.hero-button {
  padding: 12px 30px;
  border: none;
  border-radius: 30px;
  font-size: 1.1em;
  background: #ff4d6d;
  color: white;
  cursor: pointer;
  transition: 0.3s;
}
.hero-button:hover {
  transform: scale(1.05);
  background: #ff6f91;
}

/* ===== Book Image ===== */
.hero img {
  width: 320px;
  border-radius: 10px;
  box-shadow: 0 8px 20px rgba(0,0,0,0.4);
}

/* ===== Sections ===== */
.section {
  padding: 70px 50px;
}
.section h2 {
  font-size: 2em;
  margin-bottom: 15px;
  color: #ff4d6d;
}
"""

with gr.Blocks(css=custom_css, theme=gr.themes.Soft()) as landing_page:
    # Navbar
    gr.HTML("""
    <div class="navbar">
        <div class="navbar-logo"> LIT-SENSE</div>
        <div class="navbar-menu">
            <a href="#home">Home</a>
            <a href="#about">About</a>
            <a href="#contact">Contact</a>
        </div>
    </div>
    """)

    # Hero Section
    gr.HTML("""
    <div id="home" class="hero">
        <div class="hero-text">
            <p>WELCOME TO</p>
            <h1>THE BOOK RECOMMENDER!</h1>
            <p>
                Discover books tailored to your taste. 
                Just describe what you love and get AI-powered recommendations instantly!
            </p>
            <a href="#recommender">
                <button class="hero-button"> Try Recommender</button>
            </a>
        </div>
        
        
        
    </div>
    """)

    # About Section
    gr.HTML("""
    <div id="about" class="section">
        <h2>About</h2>
        <p>
            This project is a <b>Semantic Book Recommender</b>  
            Simply type a description of the kind of book you like, and the system 
            will suggest similar books across categories and tones.
        </p>
    </div>
    """)

    # Recommender Section
    gr.HTML("""<div id="recommender" class="section"><h2>✨ Try the Recommender</h2></div>""")

    with gr.Accordion("🔍 Customize your search", open=True):
        with gr.Row():
            user_query = gr.Textbox(
                label="Describe a book you like",
                placeholder="e.g. A story about friendship and adventure",
                lines=2
            )
        with gr.Row():
            category_dropdown = gr.Dropdown(
                choices=categories, label="Select a category", value="All"
            )
            tone_dropdown = gr.Dropdown(
                choices=tones, label="Select an emotional tone", value="All"
            )
        submit_button = gr.Button("🚀 Recommend Books")

    output = gr.Gallery(
        label="Recommended Books",
        columns=4,
        rows=2,
    )

    submit_button.click(
        fn=recommend_books,
        inputs=[user_query, category_dropdown, tone_dropdown],
        outputs=output
    )

    # Contact Section
    gr.HTML("""
    <div id="contact" class="section">
        <h2>Contact</h2>
        <p>👨‍💻 Created by <b>Prateek</b></p>
    </div>
    """)

if __name__ == "__main__":
    landing_page.launch()
