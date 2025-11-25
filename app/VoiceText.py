def render_voice_page():
    return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CBT Voice - UNBIN</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            color: #e2e8f0;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }

        .container {
            width: 100%;
            max-width: 900px;
            background: rgba(15, 23, 42, 0.8);
            border-radius: 20px;
            padding: 40px;
            border: 1px solid rgba(255, 255, 255, 0.1);
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
        }

        .header {
            text-align: center;
            margin-bottom: 40px;
        }

        .header h1 {
            font-size: 32px;
            background: linear-gradient(90deg, #0ea5e9 0%, #3b82f6 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 8px;
        }

        .header p {
            color: #94a3b8;
            font-size: 14px;
        }

        .question-section {
            margin-bottom: 30px;
            padding: 20px;
            background: rgba(30, 41, 59, 0.6);
            border-radius: 12px;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }

        .question-section label {
            display: block;
            color: #cbd5e1;
            font-size: 12px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 8px;
            font-weight: 600;
        }

        .question-section input {
            width: 100%;
            background: rgba(15, 23, 42, 0.8);
            border: 1px solid rgba(255, 255, 255, 0.2);
            color: #e2e8f0;
            padding: 12px;
            border-radius: 8px;
            font-size: 14px;
            outline: none;
            transition: all 0.3s ease;
        }

        .question-section input:focus {
            border-color: #0ea5e9;
            box-shadow: 0 0 0 2px rgba(14, 165, 233, 0.3);
        }

        .controls {
            display: flex;
            gap: 12px;
            margin-bottom: 20px;
            flex-wrap: wrap;
        }

        button {
            padding: 12px 24px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 14px;
            font-weight: 600;
            transition: all 0.3s ease;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .btn-start {
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: white;
        }

        .btn-start:hover:not(:disabled) {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(16, 185, 129, 0.4);
        }

        .btn-stop {
            background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
            color: white;
        }

        .btn-stop:hover:not(:disabled) {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(239, 68, 68, 0.4);
        }

        .btn-submit {
            background: linear-gradient(135deg, #0ea5e9 0%, #3b82f6 100%);
            color: white;
            flex: 1;
            min-width: 150px;
        }

        .btn-submit:hover:not(:disabled) {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(59, 130, 246, 0.4);
        }

        .btn-clear {
            background: rgba(100, 116, 139, 0.2);
            color: #cbd5e1;
            border: 1px solid rgba(100, 116, 139, 0.5);
        }

        .btn-clear:hover:not(:disabled) {
            background: rgba(100, 116, 139, 0.3);
        }

        button:disabled {
            opacity: 0.5;
            cursor: not-allowed;
        }

        .status-box {
            display: inline-block;
            padding: 8px 16px;
            background: rgba(59, 130, 246, 0.2);
            border: 1px solid rgba(59, 130, 246, 0.5);
            border-radius: 6px;
            font-size: 13px;
            color: #0ea5e9;
        }

        .status-box.recording {
            background: rgba(239, 68, 68, 0.2);
            border-color: rgba(239, 68, 68, 0.5);
            color: #ef4444;
            animation: pulse 1.5s infinite;
        }

        @keyframes pulse {
            0%, 100% { box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.7); }
            50% { box-shadow: 0 0 0 8px rgba(239, 68, 68, 0); }
        }

        .output-section {
            margin-bottom: 30px;
        }

        .output-label {
            font-size: 12px;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 10px;
            display: block;
        }

        .output-box {
            background: rgba(30, 41, 59, 0.6);
            border: 1px solid rgba(255, 255, 255, 0.2);
            padding: 16px;
            border-radius: 8px;
            min-height: 100px;
            line-height: 1.6;
            word-break: break-word;
            max-height: 250px;
            overflow-y: auto;
        }

        .output-box::-webkit-scrollbar {
            width: 6px;
        }

        .output-box::-webkit-scrollbar-track {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 10px;
        }

        .output-box::-webkit-scrollbar-thumb {
            background: rgba(59, 130, 246, 0.5);
            border-radius: 10px;
        }

        .interim {
            color: #0ea5e9;
            font-style: italic;
        }

        .score-section {
            margin-top: 30px;
            padding: 20px;
            background: rgba(16, 185, 129, 0.1);
            border: 1px solid rgba(16, 185, 129, 0.3);
            border-radius: 12px;
            display: none;
        }

        .score-section.show {
            display: block;
            animation: slideIn 0.3s ease;
        }

        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .score-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 16px;
        }

        .score-value {
            font-size: 36px;
            font-weight: bold;
            color: #10b981;
        }

        .score-label {
            font-size: 12px;
            color: #94a3b8;
            text-transform: uppercase;
        }

        .feedback-box {
            background: rgba(15, 23, 42, 0.6);
            padding: 16px;
            border-radius: 8px;
            border-left: 3px solid #10b981;
        }

        .feedback-label {
            color: #cbd5e1;
            font-weight: 600;
            margin-bottom: 8px;
            font-size: 13px;
        }

        .feedback-text {
            color: #cbd5e1;
            font-size: 14px;
            line-height: 1.6;
            margin-bottom: 12px;
        }

        .analysis-box {
            background: rgba(15, 23, 42, 0.4);
            padding: 12px;
            border-radius: 6px;
            border-left: 3px solid #0ea5e9;
            margin-top: 12px;
        }

        .analysis-label {
            color: #94a3b8;
            font-size: 12px;
            text-transform: uppercase;
            margin-bottom: 6px;
        }

        .analysis-text {
            color: #cbd5e1;
            font-size: 13px;
            line-height: 1.5;
        }

        .alert {
            padding: 12px;
            background: rgba(239, 68, 68, 0.1);
            border: 1px solid rgba(239, 68, 68, 0.3);
            border-radius: 8px;
            color: #fca5a5;
            margin-bottom: 20px;
            display: none;
        }

        .alert.show {
            display: block;
        }

        .language-select {
            margin-bottom: 20px;
        }

        .language-select label {
            display: inline-block;
            margin-right: 12px;
            color: #cbd5e1;
            font-size: 14px;
        }

        .language-select select {
            background: rgba(30, 41, 59, 0.8);
            border: 1px solid rgba(255, 255, 255, 0.2);
            color: #e2e8f0;
            padding: 8px 12px;
            border-radius: 6px;
            cursor: pointer;
            outline: none;
            transition: all 0.3s ease;
        }

        .language-select select:hover {
            border-color: #3b82f6;
        }

        .language-select select:focus {
            border-color: #0ea5e9;
            box-shadow: 0 0 0 2px rgba(14, 165, 233, 0.3);
        }

        @media (max-width: 768px) {
            .container {
                padding: 20px;
            }

            .header h1 {
                font-size: 24px;
            }

            .controls {
                flex-direction: column;
            }

            button {
                width: 100%;
                justify-content: center;
            }

            .btn-submit {
                min-width: auto;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1><i class="fas fa-microphone"></i> CBT Voice - UNBIN</h1>
            <p>Ujian Berbasis Komputer dengan Suara</p>
        </div>

        <div id="alert" class="alert"></div>

        <div class="language-select">
            <label for="lang">Bahasa:</label>
            <select id="lang">
                <option value="id-ID">Bahasa Indonesia</option>
                <option value="en-US">English (US)</option>
            </select>
        </div>

        <div class="question-section">
            <label for="question">Pertanyaan (Soal):</label>
            <input type="text" id="question" placeholder="Masukkan pertanyaan ujian..." />
        </div>

        <div class="controls">
            <button id="startBtn" class="btn-start">
                <i class="fas fa-play"></i> Mulai Rekam
            </button>
            <button id="stopBtn" class="btn-stop" disabled>
                <i class="fas fa-stop"></i> Berhenti
            </button>
            <div class="status-box" id="status">Siap</div>
        </div>

        <div class="output-section">
            <span class="output-label">Hasil Pengenalan Suara</span>
            <div class="output-box">
                <div id="final"></div>
                <div id="interim" class="interim"></div>
            </div>
        </div>

        <div class="controls">
            <button id="submitBtn" class="btn-submit">
                <i class="fas fa-paper-plane"></i> Kirim Jawaban untuk Dinilai
            </button>
            <button id="clearBtn" class="btn-clear">
                <i class="fas fa-trash"></i> Hapus
            </button>
        </div>

        <div id="scoreSection" class="score-section">
            <div class="score-header">
                <div>
                    <div class="score-label">Skor Anda</div>
                    <div class="score-value" id="scoreValue">-</div>
                </div>
            </div>

            <div class="feedback-box">
                <div class="feedback-label"><i class="fas fa-comment-dots"></i> Feedback</div>
                <div class="feedback-text" id="feedbackText">-</div>

                <div class="analysis-box">
                    <div class="analysis-label"><i class="fas fa-magnifying-glass"></i> Analisis</div>
                    <div class="analysis-text" id="analysisText">-</div>
                </div>
            </div>
        </div>
    </div>

    <script>
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        const startBtn = document.getElementById('startBtn');
        const stopBtn = document.getElementById('stopBtn');
        const submitBtn = document.getElementById('submitBtn');
        const clearBtn = document.getElementById('clearBtn');
        const finalEl = document.getElementById('final');
        const interimEl = document.getElementById('interim');
        const status = document.getElementById('status');
        const alert = document.getElementById('alert');
        const langSelect = document.getElementById('lang');
        const questionInput = document.getElementById('question');
        const scoreSection = document.getElementById('scoreSection');

        let recognition = null;
        let isRecording = false;

        if (!SpeechRecognition) {
            alert.innerHTML = '❌ Browser Anda tidak mendukung Web Speech API. Gunakan <b>Google Chrome, Microsoft Edge, atau Safari</b>';
            alert.classList.add('show');
            startBtn.disabled = true;
        } else {
            recognition = new SpeechRecognition();
            recognition.continuous = true;
            recognition.interimResults = true;

            recognition.onstart = function() {
                isRecording = true;
                startBtn.disabled = true;
                stopBtn.disabled = false;
                status.textContent = '🎤 Mendengarkan...';
                status.classList.add('recording');
            };

            recognition.onend = function() {
                isRecording = false;
                startBtn.disabled = false;
                stopBtn.disabled = true;
                status.textContent = '✓ Siap';
                status.classList.remove('recording');
            };

            recognition.onresult = function(event) {
                let interim = '';
                let final = finalEl.textContent;

                for (let i = event.resultIndex; i < event.results.length; i++) {
                    const transcript = event.results[i][0].transcript;
                    if (event.results[i].isFinal) {
                        final += (final && final.slice(-1) !== '\n' ? ' ' : '') + transcript;
                    } else {
                        interim += transcript;
                    }
                }

                finalEl.textContent = final;
                interimEl.textContent = interim;
            };

            recognition.onerror = function(event) {
                let errorMsg = 'Error: ';
                switch(event.error) {
                    case 'network':
                        errorMsg += 'Masalah jaringan';
                        break;
                    case 'audio':
                        errorMsg += 'Masalah mikrofon';
                        break;
                    case 'not-allowed':
                        errorMsg += 'Izin mikrofon ditolak';
                        break;
                    default:
                        errorMsg += event.error;
                }
                alert.textContent = errorMsg;
                alert.classList.add('show');
            };
        }

        startBtn.addEventListener('click', function() {
            if (!SpeechRecognition) {
                alert.innerHTML = '❌ Browser tidak mendukung Speech Recognition';
                alert.classList.add('show');
                return;
            }
            recognition.lang = langSelect.value;
            recognition.start();
        });

        stopBtn.addEventListener('click', function() {
            recognition.stop();
        });

        submitBtn.addEventListener('click', async function() {
            const question = questionInput.value.trim();
            const answer = finalEl.textContent.trim();

            if (!question) {
                alert.textContent = '❌ Silakan masukkan pertanyaan';
                alert.classList.add('show');
                return;
            }

            if (!answer) {
                alert.textContent = '❌ Silakan rekam jawaban terlebih dahulu';
                alert.classList.add('show');
                return;
            }

            submitBtn.disabled = true;
            submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Sedang Menilai...';
            alert.classList.remove('show');

            try {
                const response = await fetch('/score-answer', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({
                        question: question,
                        user_answer: answer
                    })
                });

                const data = await response.json();

                if (data.score !== undefined) {
                    document.getElementById('scoreValue').textContent = data.score;
                    document.getElementById('feedbackText').textContent = data.feedback || '-';
                    document.getElementById('analysisText').textContent = data.analysis || '-';
                    scoreSection.classList.add('show');
                } else if (data.error) {
                    alert.textContent = '❌ Error: ' + data.error;
                    alert.classList.add('show');
                }
            } catch (error) {
                alert.textContent = '❌ Gagal menghubungi server: ' + error.message;
                alert.classList.add('show');
            } finally {
                submitBtn.disabled = false;
                submitBtn.innerHTML = '<i class="fas fa-paper-plane"></i> Kirim Jawaban untuk Dinilai';
            }
        });

        clearBtn.addEventListener('click', function() {
            finalEl.textContent = '';
            interimEl.textContent = '';
            scoreSection.classList.remove('show');
            alert.classList.remove('show');
        });
    </script>
</body>
</html>
    """
