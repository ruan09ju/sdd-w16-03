"""介面：只負責 Gradio 畫面。"""
import gradio as gr

import config
import database
import service

HEADERS = ["編號", "書名", "類別", "書況", "價格"]


def on_search(category):
    message, rows = service.search_books(category)
    return message, gr.update(value=rows or [[""] * len(HEADERS)], visible=bool(rows))


def build_ui():
    with gr.Blocks(title="AI 二手教科書交換平台") as demo:
        gr.Markdown("# AI 二手教科書交換平台")
        gr.Markdown("使用說明：輸入一句話刊登二手書，可依類別查詢，售出後輸入編號標記。")

        gr.Markdown("## 刊登二手書")
        description = gr.Textbox(label="一句話描述", placeholder="微積分課本八成新，賣 300 元")
        post_button = gr.Button("刊登")
        post_result = gr.Textbox(label="結果", interactive=False)
        post_button.click(lambda text: service.post_book(text),
                          description, post_result)

        gr.Markdown("## 查詢")
        category = gr.Dropdown([config.ALL_CATEGORIES] + config.CATEGORIES,
                               value=config.ALL_CATEGORIES, label="類別")
        search_button = gr.Button("查詢")
        search_message = gr.Markdown()
        table = gr.Dataframe(headers=HEADERS, interactive=False, visible=False)
        search_button.click(on_search, category, [search_message, table])

        gr.Markdown("## 標記已售出")
        listing_id = gr.Textbox(label="刊登編號")
        sold_button = gr.Button("標記已售出")
        sold_result = gr.Textbox(label="結果", interactive=False)
        sold_button.click(lambda text: service.mark_sold(text), listing_id, sold_result)
    return demo


if __name__ == "__main__":
    database.init_db()
    build_ui().launch()
