from flask import Blueprint, render_template

web = Blueprint("web", __name__)

@web.get("/")
def index_page():
    """Render main AiMe chat interface"""
    return render_template("index.html")

@web.get("/voice")
def voice_page():
    """Render CBT Voice - UNBIN exam interface"""
    return render_template("voice.html")