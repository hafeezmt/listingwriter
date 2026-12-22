"""Gradio theme and custom CSS for the ListingWriter page."""

import gradio as gr


# ---------- Design ----------
GREEN = "#0B5D3B"
GREEN_DARK = "#08432B"
GOLD = "#C8963E"
CREAM = "#F7F3EA"
INK = "#1C2B24"

theme = gr.themes.Base(
    primary_hue="emerald",
    neutral_hue="stone",
    radius_size=gr.themes.sizes.radius_lg,
    font=[gr.themes.GoogleFont("DM Sans"), "ui-sans-serif", "system-ui", "sans-serif"],
).set(
    body_background_fill=CREAM,
    body_background_fill_dark=CREAM,
    body_text_color=INK,
    body_text_color_dark=INK,
    block_background_fill="#FFFFFF",
    block_background_fill_dark="#FFFFFF",
    block_border_color="#E7DFCF",
    block_border_color_dark="#E7DFCF",
    block_label_text_color=GREEN,
    block_label_text_color_dark=GREEN,
    block_label_background_fill="#FFFFFF",
    block_label_background_fill_dark="#FFFFFF",
    block_title_text_color=GREEN,
    block_title_text_color_dark=GREEN,
    input_background_fill="#FBF9F4",
    input_background_fill_dark="#FBF9F4",
    input_border_color="#E0D6C2",
    input_border_color_dark="#E0D6C2",
    input_border_color_focus=GREEN,
    input_border_color_focus_dark=GREEN,
    button_primary_background_fill=GREEN,
    button_primary_background_fill_dark=GREEN,
    button_primary_background_fill_hover=GREEN_DARK,
    button_primary_background_fill_hover_dark=GREEN_DARK,
    button_primary_text_color="#FFFFFF",
    button_primary_text_color_dark="#FFFFFF",
    button_secondary_background_fill="#FFFFFF",
    button_secondary_background_fill_dark="#FFFFFF",
    button_secondary_text_color=GREEN,
    button_secondary_text_color_dark=GREEN,
    table_even_background_fill="#FFFFFF",
    table_even_background_fill_dark="#FFFFFF",
    table_odd_background_fill="#FBF9F4",
    table_odd_background_fill_dark="#FBF9F4",
    table_row_focus="#E6F2EB",
    table_row_focus_dark="#E6F2EB",
    table_text_color=INK,
    table_text_color_dark=INK,
    table_border_color="#E7DFCF",
    table_border_color_dark="#E7DFCF",
)

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&display=swap');

.gradio-container { max-width: 1120px !important; margin: 0 auto !important; }
footer { display: none !important; }

/* Hero */
#hero {
  background: linear-gradient(135deg, #0B5D3B 0%, #0E7A4D 60%, #148A58 100%);
  border-radius: 22px;
  padding: 36px 36px 30px 36px;
  margin: 8px 0 22px 0;
  position: relative;
  overflow: hidden;
}
#hero::after {
  content: "";
  position: absolute; right: -60px; top: -60px;
  width: 240px; height: 240px; border-radius: 50%;
  background: radial-gradient(circle, rgba(200,150,62,.55), rgba(200,150,62,0) 70%);
}
#hero h1 {
  font-family: 'Fraunces', Georgia, serif;
  color: #FFFFFF !important;
  font-size: 2.4rem; line-height: 1.1; margin: 0 0 10px 0;
}
#hero p { color: #D8EFE3 !important; font-size: 1.05rem; margin: 0 0 18px 0; max-width: 640px; }
#hero .chips span {
  display: inline-block; margin: 0 8px 8px 0; padding: 6px 14px;
  border-radius: 999px; font-size: .82rem; font-weight: 600;
  background: rgba(255,255,255,.14); color: #FFFFFF;
  border: 1px solid rgba(255,255,255,.28);
}
#hero .chips span.gold { background: #C8963E; border-color: #C8963E; color: #1C2B24; }

/* Section titles */
.step-title h3 {
  font-family: 'Fraunces', Georgia, serif;
  color: #0B5D3B !important; margin: 4px 0 8px 0 !important; font-size: 1.25rem;
}

/* Cards */
.card { border-radius: 18px !important; border: 1px solid #E7DFCF !important;
        box-shadow: 0 6px 20px rgba(11,93,59,.06); }

/* Output cards */
.out-card { border-radius: 18px !important; overflow: hidden;
            border: 1px solid #E7DFCF !important; border-top-width: 5px !important;
            box-shadow: 0 6px 20px rgba(11,93,59,.06); margin-bottom: 14px; }
.out-card.full { border-top-color: #0B5D3B !important; }
.out-card.wa   { border-top-color: #25D366 !important; }
.out-card.ig   { border-top-color: #D6249F !important; }
.out-card textarea { font-size: 0.98rem !important; line-height: 1.6 !important; }

/* Buttons */
#go-btn { font-size: 1.1rem !important; font-weight: 700 !important;
          padding: 14px 18px !important; border-radius: 14px !important;
          box-shadow: 0 8px 20px rgba(11,93,59,.28); }
#clear-btn { border-radius: 14px !important; }

/* Examples */
#examples-wrap { margin-top: 6px; }
#examples-wrap table { font-size: .85rem; }

#examples-wrap table, #examples-wrap .table-wrap { background: #FFFFFF !important; }
#examples-wrap td, #examples-wrap td * { background: #FFFFFF !important; color: #1C2B24 !important; }
#examples-wrap tr:nth-child(even) td { background: #FBF9F4 !important; }
#examples-wrap tr:hover td { background: #E6F2EB !important; cursor: pointer; }
#examples-wrap th { background: #F1EBDD !important; color: #0B5D3B !important; }

#footer-note { text-align: center; color: #7A7466; font-size: .88rem; margin: 18px 0 6px 0; }

@media (max-width: 720px) {
  .gradio-container { padding: 0 8px !important; }
  #hero { padding: 24px 20px; border-radius: 16px; }
  #hero h1 { font-size: 1.8rem; }
  #hero p { font-size: .98rem; }
  #go-btn { font-size: 1rem !important; padding: 12px 14px !important; }
}
"""
