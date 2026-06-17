import os
import sqlite3
from flask import Flask, render_template_string, send_from_directory, request, redirect, url_for, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOWNLOAD_FOLDER = os.path.join(BASE_DIR, 'files')
DATABASE_PATH = os.path.join(BASE_DIR, 'database.db')

app.config['DOWNLOAD_FOLDER'] = DOWNLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # Όριο 16MB
ALLOWED_EXTENSIONS = {'py'}

def init_db():
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS scripts (
            filename TEXT PRIMARY KEY,
            info TEXT,
            libs TEXT,
            downloads INTEGER DEFAULT 0,
            likes INTEGER DEFAULT 0
        )
    ''')
    
    # Εδώ είναι η ΠΛΗΡΗΣ λίστα σου με τις σωστές πληροφορίες και βιβλιοθήκες
    default_scripts = [
        ("austonaut game.py", "Ένα arcade παιχνίδι με αστροναύτη.", "pygame", 0, 0),
        ("rock paper scisors with camera.py", "Πέτρα, ψαλίδι, χαρτί με αναγνώριση μέσω κάμερας.", "opencv-python, mediapipe", 0, 0),
        ("AUTO CLICKER.py", "Εργαλείο για αυτόματα κλικ στο σημείο του κέρσορα.", "pyautogui, pynput", 0, 0),
        ("close pc.py", "Script που κλείνει αυτόματα τον υπολογιστή.", "Δεν χρειάζεται εξωτερικές βιβλιοθήκες", 0, 0),
        ("COPY READER.py", "Αναγιγνώσκει ή αντιγράφει δεδομένα κειμένου.", "pyperclip", 0, 0),
        ("Duplicate File Finder.py", "Σαρώνει έναν φάκελο και βρίσκει διπλότυπα αρχεία.", "Δεν χρειάζεται εξωτερικές βιβλιοθήκες", 0, 0),
        ("euro to dollars.py", "Μετατροπέας νομισμάτων σε πραγματικό χρόνο.", "requests", 0, 0),
        ("MORS CODE.py", "Μεταφράζει κείμενο σε κώδικα Μορς.", "Δεν χρειάζεται εξωτερικές βιβλιοθήκες", 0, 0),
        ("password manager.py", "Ασφαλής αποθήκευση και διαχείριση κωδικών πρόσβασης.", "cryptography", 0, 0),
        ("QR CODE MAKER.py", "Δημιουργεί κώδικες QR από links ή κείμενα.", "qrcode, pillow", 0, 0),
        ("screen recorder.py", "Καταγράφει την οθόνη του υπολογιστή σε αρχείο βίντεο.", "opencv-python, pyautogui, numpy", 0, 0),
        ("speech to writting.py", "Μετατρέπει τη φωνή σας σε γραπτό κείμενο.", "SpeechRecognition, pyaudio", 0, 0),
        ("tv all over the world.py", "Script για αναπαραγωγή live καναλιών τηλεόρασης μέσω IPTV.", "requests, vlc", 0, 0),
        ("youtube downloader.py", "Λήψη βίντεο ή ήχου απευθείας από το YouTube.", "pytube, yt-dlp", 0, 0),
        ("μαθημα python για αρχαριους.word.py", "Εκπαιδευτικό script με βασικά μαθήματα Python.", "Δεν χρειάζεται εξωτερικές βιβλιοθήκες", 0, 0)
    ]
    
    cursor.executemany('INSERT OR IGNORE INTO scripts VALUES (?, ?, ?, ?, ?)', default_scripts)
    conn.commit()
    conn.close()

def get_db_connection():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

init_db()

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="el">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Python Scripts HUB</title>
    <style>
        :root {
            --bg-main: #0b0f19;
            --bg-container: #151f32;
            --bg-card: #1d2b44;
            --accent: #0ea5e9;
            --accent-hover: #0284c7;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --border: #2e3f5b;
            --success: #10b981;
        }

        body { font-family: 'Segoe UI', system-ui, sans-serif; margin: 0; padding: 40px 20px; background-color: var(--bg-main); color: var(--text-main); }
        .container { max-width: 950px; margin: 0 auto; background: var(--bg-container); padding: 40px; border-radius: 16px; box-shadow: 0 20px 40px rgba(0, 0, 0, 0.4); }
        h1 { border-bottom: 1px solid var(--border); padding-bottom: 20px; margin-top: 0; font-size: 2.2rem; }
        h2 { margin-top: 40px; border-bottom: 1px solid var(--border); padding-bottom: 12px; font-size: 1.5rem; }
        
        .search-bar { width: 100%; padding: 14px; background: var(--bg-main); border: 1px solid var(--border); border-radius: 8px; color: white; font-size: 1rem; margin-bottom: 20px; box-sizing: border-box; }
        .search-bar:focus { border-color: var(--accent); outline: none; }

        ul { list-style-type: none; padding: 0; }
        .script-item { background: var(--bg-card); margin: 12px 0; padding: 20px; border-radius: 8px; display: flex; justify-content: space-between; align-items: center; border: 1px solid var(--border); transition: all 0.2s; }
        .script-item:hover { border-color: var(--accent); background: #233350; }

        .filename { font-weight: 600; color: #f1f5f9; display: flex; align-items: center; gap: 12px; }
        .stats { font-size: 0.85rem; color: var(--text-muted); margin-top: 4px; display: flex; gap: 15px; }
        .actions { display: flex; gap: 8px; align-items: center; }
        
        .btn { padding: 8px 14px; border-radius: 6px; font-weight: 600; cursor: pointer; text-decoration: none; font-size: 0.9rem; border: none; transition: background 0.2s; }
        .btn-blue { background: var(--accent); color: white; }
        .btn-blue:hover { background: var(--accent-hover); }
        .btn-gray { background: #334155; color: white; }
        .btn-gray:hover { background: #475569; }
        .btn-like { background: #27272a; color: #f43f5e; border: 1px solid #3f3f46; }
        .btn-like:hover { background: #3f3f46; }

        /* MODAL */
        .modal { position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.7); display: none; justify-content: center; align-items: center; z-index: 1000; }
        .modal-content { background: var(--bg-container); padding: 30px; border-radius: 12px; width: 80%; max-width: 750px; max-height: 80vh; overflow-y: auto; border: 1px solid var(--border); position: relative; }
        pre { background: var(--bg-main); padding: 15px; border-radius: 6px; color: #38bdf8; overflow-x: auto; font-family: monospace; }
        .close-modal { position: absolute; top: 15px; right: 20px; font-size: 1.5rem; cursor: pointer; color: var(--text-muted); }

        .upload-section { background: var(--bg-card); border: 1px dashed var(--border); padding: 24px; border-radius: 12px; text-align: center; }
        .chat-container { background: var(--bg-card); border-radius: 12px; border: 1px solid var(--border); padding: 24px; }
        .chat-box { height: 250px; overflow-y: auto; border: 1px solid var(--border); background: var(--bg-main); border-radius: 8px; padding: 20px; display: flex; flex-direction: column; gap: 12px; }
        .msg { max-width: 80%; padding: 12px 16px; border-radius: 8px; font-size: 0.95rem; line-height: 1.5; }
        .msg.user { background: var(--accent); color: white; align-self: flex-end; }
        .msg.ai { background: #24344f; color: #f1f5f9; align-self: flex-start; border-left: 3px solid var(--accent); }
        .chat-input-area { display: flex; gap: 12px; margin-top: 12px; }
        .chat-input { flex: 1; background: var(--bg-main); border: 1px solid var(--border); padding: 14px; border-radius: 6px; color: white; }
    </style>
</head>
<body>

    <div class="container">
        <h1>Python Scripts Repository Hub</h1>
        
        <input type="text" id="searchBar" class="search-bar" placeholder="🔍 Αναζήτηση script σε πραγματικό χρόνο..." onkeyup="filterScripts()">

        <ul id="scriptList">
        {% for file in files %}
            <li class="script-item">
                <div>
                    <span class="filename">
                        {% if 'game' in file.filename.lower() or 'scisors' in file.filename.lower() %}🎮
                        {% elif 'clicker' in file.filename.lower() or 'pc' in file.filename.lower() %}⚙️
                        {% elif 'password' in file.filename.lower() or 'finder' in file.filename.lower() %}🔒
                        {% else %}📄{% endif %}
                        {{ file.filename }}
                    </span>
                    <div class="stats">
                        <span>📥 Λήψεις: <strong id="down-{{ file.filename }}">{{ file.downloads }}</strong></span>
                        <span>❤️ Likes: <strong id="like-{{ file.filename }}">{{ file.likes }}</strong></span>
                    </div>
                </div>
                <div class="actions">
                    <button class="btn btn-like" onclick="likeScript('{{ file.filename }}')">❤️</button>
                    <button class="btn btn-gray" onclick="viewCode('{{ file.filename }}')">👁️ View</button>
                    <button class="btn btn-gray" onclick="copyToClipboard('{{ file.filename }}')">📋 Copy</button>
                    <a class="btn btn-blue" href="{{ url_for('download_file', filename=file.filename) }}" onclick="incrementDownload('{{ file.filename }}')">Download</a>
                </div>
            </li>
        {% else %}
            <li style="text-align:center; padding:20px; color:var(--text-muted);">Δεν βρέθηκαν αρχεία στον φάκελο 'files'.</li>
        {% endfor %}
        </ul>

        <h2>🚀 Ανέβασε ένα νέο Script!</h2>
        <div class="upload-section">
            <form method="POST" action="/upload" enctype="multipart/form-data" style="display:flex; flex-direction:column; gap:15px; align-items:center;">
                <input type="file" name="file" accept=".py" required>
                <button type="submit" class="btn btn-blue" style="background:#10b981;">Υποβολή Κώδικα</button>
            </form>
        </div>

        <h2>🤖 Αυτοματοποιημένος Βοηθός AI</h2>
        <div class="chat-container">
            <div class="chat-box" id="chatBox">
                <div class="msg ai">Γεια σας! Ρωτήστε με για τις βιβλιοθήκες οποιουδήποτε script της λίστασ.</div>
            </div>
            <div class="chat-input-area">
                <input type="text" id="userInput" class="chat-input" placeholder="π.χ. Τι βιβλιοθήκες θέλει το AUTO CLICKER;" onkeypress="if(event.key==='Enter') sendMessage()">
                <button class="btn btn-blue" onclick="sendMessage()">Αποστολή</button>
            </div>
        </div>
    </div>

    <div id="codeModal" class="modal">
        <div class="modal-content">
            <span class="close-modal" onclick="closeModal()">&times;</span>
            <h3 id="modalTitle" style="margin-top:0;">Όνομα Αρχείου</h3>
            <pre><code id="codeBlock">Loading...</code></pre>
        </div>
    </div>

    <script>
        const scriptDatabase = {{ script_info | tojson }};

        function filterScripts() {
            let input = document.getElementById('searchBar').value.toLowerCase();
            let items = document.getElementsByClassName('script-item');
            for (let item of items) {
                let name = item.querySelector('.filename').textContent.toLowerCase();
                item.style.display = name.includes(input) ? "flex" : "none";
            }
        }

        function viewCode(filename) {
            document.getElementById('modalTitle').textContent = filename;
            document.getElementById('codeBlock').textContent = "Φόρτωση κώδικα...";
            document.getElementById('codeModal').style.display = "flex";
            
            fetch(`/get_code/${filename}`)
                .then(res => res.json())
                .then(data => { document.getElementById('codeBlock').textContent = data.code; });
        }

        function closeModal() { document.getElementById('codeModal').style.display = "none"; }

        function copyToClipboard(filename) {
            fetch(`/get_code/${filename}`)
                .then(res => res.json())
                .then(data => {
                    navigator.clipboard.writeText(data.code);
                    alert(`Ο κώδικας του ${filename} αντιγράφηκε!`);
                });
        }

        function likeScript(filename) {
            fetch(`/like/${filename}`, { method: 'POST' })
                .then(res => res.json())
                .then(data => { if(data.success) document.getElementById(`like-${filename}`).textContent = data.likes; });
        }

        function incrementDownload(filename) {
            setTimeout(() => {
                fetch(`/download_count/${filename}`)
                    .then(res => res.json())
                    .then(data => { document.getElementById(`down-${filename}`).textContent = data.downloads; });
            }, 500);
        }

        function sendMessage() {
            let input = document.getElementById('userInput');
            let text = input.value.trim();
            if (!text) return;

            appendMessage(text, 'user');
            input.value = '';

            setTimeout(() => {
                let reply = "Δεν κατάφερα να βρω πληροφορίες. Βεβαιωθείτε ότι γράψατε σωστά το όνομα.";
                let query = text.toLowerCase();
                
                for (let filename in scriptDatabase) {
                    let cleanName = filename.toLowerCase().replace('.py', '');
                    if (query.includes(cleanName)) {
                        reply = `Για το <strong>${filename}</strong>, οι βιβλιοθήκες είναι: <code>${scriptDatabase[filename].libs}</code>.`;
                        break;
                    }
                }
                appendMessage(reply, 'ai');
            }, 300);
        }

        function appendMessage(text, sender) {
            let chatBox = document.getElementById('chatBox');
            let msgDiv = document.createElement('div');
            msgDiv.classList.add('msg', sender);
            if (sender === 'ai') msgDiv.innerHTML = text;
            else msgDiv.textContent = text;
            chatBox.appendChild(msgDiv);
            chatBox.scrollTop = chatBox.scrollHeight;
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    if not os.path.exists(app.config['DOWNLOAD_FOLDER']):
        os.makedirs(app.config['DOWNLOAD_FOLDER'])
    
    # Διαβάζει ΜΟΝΟ τα πραγματικά αρχεία (όχι τους φακέλους)
    raw_files = os.listdir(app.config['DOWNLOAD_FOLDER'])
    actual_files = []
    
    for f in raw_files:
        full_path = os.path.join(app.config['DOWNLOAD_FOLDER'], f)
        # Αγνοεί τους φακέλους (π.χ. password manager φάκελος)
        if os.path.isfile(full_path):
            actual_files.append(f)
            
    conn = get_db_connection()
    
    # Συγχρονισμός: Ανεβάζει αυτόματα στη βάση ό,τι υπάρχει στον φάκελο
    for filename in actual_files:
        # Αν το αρχείο δεν έχει .py στο όνομα (λόγω Windows), το κρατάμε όπως είναι για να το βρίσκει ο δίσκος
        conn.execute('INSERT OR IGNORE INTO scripts (filename, info, libs) VALUES (?, ?, ?)',
                     (filename, "Script του αποθετηρίου σας.", "Δεν έχουν οριστεί βιβλιοθήκες"))
    conn.commit()
    
    # Εμφάνιση μόνο των αρχείων που υπάρχουν όντως στον φάκελο
    files = []
    if actual_files:
        placeholders = ','.join('?' for _ in actual_files)
        files = conn.execute(f'SELECT * FROM scripts WHERE filename IN ({placeholders})', actual_files).fetchall()
        
    conn.close()
    
    script_info = {f['filename']: {"libs": f['libs']} for f in files}
    return render_template_string(HTML_TEMPLATE, files=files, script_info=script_info)

@app.route('/get_code/<path:filename>')
def get_code(filename):
    # Δοκιμάζει να διαβάσει το αρχείο ακριβώς όπως είναι αποθηκευμένο
    possible_paths = [
        os.path.join(app.config['DOWNLOAD_FOLDER'], filename),
        os.path.join(app.config['DOWNLOAD_FOLDER'], filename + ".py") # fallback
    ]
    
    for path in possible_paths:
        if os.path.exists(path) and os.path.isfile(path):
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    return jsonify({"code": f.read()})
            except UnicodeDecodeError:
                try:
                    with open(path, 'r', encoding='cp1253') as f: # Υποστήριξη για ελληνικά Windows
                        return jsonify({"code": f.read()})
                except:
                    pass
                    
    return jsonify({"code": f"# Σφάλμα: Το αρχείο '{filename}' δεν βρέθηκε ή είναι φάκελος."})

@app.route('/like/<path:filename>', methods=['POST'])
def like_script(filename):
    conn = get_db_connection()
    conn.execute('UPDATE scripts SET likes = likes + 1 WHERE filename = ?', (filename,))
    conn.commit()
    row = conn.execute('SELECT likes FROM scripts WHERE filename = ?', (filename,)).fetchone()
    conn.close()
    return jsonify({"success": True, "likes": row['likes']})

@app.route('/download_count/<path:filename>')
def download_count(filename):
    conn = get_db_connection()
    conn.execute('UPDATE scripts SET downloads = downloads + 1 WHERE filename = ?', (filename,))
    conn.commit()
    row = conn.execute('SELECT downloads FROM scripts WHERE filename = ?', (filename,)).fetchone()
    conn.close()
    return jsonify({"downloads": row['downloads']})

@app.route('/download/<path:filename>')
def download_file(filename):
    return send_from_directory(app.config['DOWNLOAD_FOLDER'], filename, as_attachment=True)

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files: return redirect(url_for('index'))
    file = request.files['file']
    if file.filename == '': return redirect(url_for('index'))
    
    filename = secure_filename(file.filename)
    file.save(os.path.join(app.config['DOWNLOAD_FOLDER'], filename))
    
    conn = get_db_connection()
    conn.execute('INSERT OR IGNORE INTO scripts (filename, info, libs) VALUES (?, ?, ?)',
                 (filename, "Script κοινότητας.", "Δεν έχουν οριστεί"))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)
