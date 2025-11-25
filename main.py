import google.generativeai as genai
import json

# Konfigurasi API Key
genai.configure(api_key="AIzaSyD4E_raghrqvrhc7oOhuwet3ze06HIFbIU")  

# Pilih model
model = genai.GenerativeModel("models/gemini-2.5-flash")

def generate_text(prompt: str):
    """Generate text response from AiMe AI"""
    response = model.generate_content(prompt)
    return response.text

def score_answer(user_answer: str, question: str) -> dict:
    """
    Score user's answer for CBT (Computer Based Testing) Voice - UNBIN
    
    Args:
        user_answer: The user's answer (converted from voice to text)
        question: The question being asked
    
    Returns:
        dict: Contains score and feedback
    """
    scoring_prompt = f"""
    Anda adalah evaluator ujian. Berikan penilaian untuk jawaban berikut:
    
    Pertanyaan: {question}
    Jawaban Siswa: {user_answer}
    
    Berikan respons dalam format JSON dengan struktur:
    {{
        "score": <nilai 0-100>,
        "feedback": "<feedback singkat>",
        "analysis": "<analisis jawaban>"
    }}
    
    Pastikan skor akurat dan feedback konstruktif.
    """
    
    try:
        response = model.generate_content(scoring_prompt)
        # Parse JSON dari response
        response_text = response.text
        # Hapus markdown code blocks jika ada
        if '```json' in response_text:
            response_text = response_text.split('```json')[1].split('```')[0]
        elif '```' in response_text:
            response_text = response_text.split('```')[1].split('```')[0]
        
        result = json.loads(response_text.strip())
        return result
    except Exception as e:
        return {
            "score": 0,
            "feedback": "Gagal memproses penilaian",
            "analysis": str(e),
            "error": True
        }