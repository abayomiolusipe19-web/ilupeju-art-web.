from flask import Flask, request, redirect, url_for
import os

app = Flask(__name__)
# Cloud hosting uses /tmp for storage
UPLOAD_FOLDER = '/tmp/uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <script src="https://cdn.tailwindcss.com"></script>
        <title>Ilupeju Art</title>
    </head>
    <body class="bg-black text-white p-6 font-sans">
        <h1 class="text-4xl font-black text-green-500 text-center mb-8 uppercase">Ilupeju Art</h1>
        
        <div class="bg-zinc-900 p-6 rounded-3xl border border-zinc-800 mb-6">
            <h2 class="text-xl font-bold mb-4">🔍 FIND YOUR PHOTOS</h2>
            <form action="/search" method="POST" class="space-y-4">
                <input type="text" name="name" placeholder="Enter Your Name..." class="w-full p-4 bg-black border border-zinc-700 rounded-xl text-white">
                <button type="submit" class="w-full bg-white text-black font-bold py-4 rounded-xl">SEARCH GALLERY</button>
            </form>
        </div>

        <div class="bg-zinc-900 p-6 rounded-3xl border border-zinc-800">
            <h2 class="text-xl font-bold text-green-500 mb-4 uppercase text-center">🎓 Academy Registration</h2>
            <form action="https://formspree.io/f/YOUR_ID" method="POST" class="space-y-4">
                <input type="text" name="s_name" placeholder="Full Name" required class="w-full p-4 bg-black border border-zinc-700 rounded-xl text-white">
                <input type="tel" name="s_phone" placeholder="WhatsApp Number" required class="w-full p-4 bg-black border border-zinc-700 rounded-xl text-white">
                <button type="submit" class="w-full bg-green-500 text-black font-bold py-4 rounded-xl">SUBMIT REGISTRATION</button>
            </form>
        </div>
        <a href="/admin" class="block text-center mt-10 text-zinc-700 text-[10px] uppercase">Admin Login</a>
    </body>
    </html>
    '''

@app.route('/admin')
def admin():
    return '''
    <body class="bg-zinc-950 text-white p-6">
        <h2 class="text-2xl font-bold text-green-500 mb-6">ADMIN UPLOAD</h2>
        <form action="/upload" method="POST" enctype="multipart/form-data" class="space-y-6">
            <input type="text" name="folder" placeholder="Client Name" class="w-full p-4 bg-zinc-900 rounded-xl" required>
            <input type="file" name="files" multiple class="w-full p-4 bg-zinc-900 rounded-xl" required>
            <button type="submit" class="w-full bg-green-500 p-4 rounded-xl text-black font-bold">UPLOAD NOW</button>
        </form>
    </body>
    '''

@app.route('/upload', methods=['POST'])
def upload_files():
    folder = request.form.get('folder').strip()
    files = request.files.getlist('files')
    path = os.path.join(UPLOAD_FOLDER, folder)
    if not os.path.exists(path): os.makedirs(path)
    for f in files: f.save(os.path.join(path, f.filename))
    return '<h1>Success!</h1><a href="/">Home</a>'

@app.route('/search', methods=['POST'])
def search():
    query = request.form.get('name').lower()
    # Search logic to show download buttons
    return f'Searching for {query}... (We will finish this once live!)'

if __name__ == "__main__":
    app.run()
  
