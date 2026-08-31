from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="DevCard Generator", description="Instant Custom Developer Profile Card Generator with FastAPI Backend")

# Pydantic Model for incoming card datavalidation
class DevCardModel(BaseModel):
    name: str
    title: str
    bio: str
    skills: List[str]
    github: Optional[str] = ""
    linkedin: Optional[str] = ""
    theme: str = "cyberpunk"

# In-memory database list to store saved cards
saved_cards = []

@app.post("/api/save-card")
def save_card(card: DevCardModel):
    saved_cards.append(card.dict())
    return {
        "status": "success", 
        "message": "Card saved to server successfully!", 
        "total_saved": len(saved_cards)
    }

@app.get("/api/cards", response_model=List[DevCardModel])
def get_cards():
    return saved_cards

@app.get("/", response_class=HTMLResponse)
def read_root():
    return """
<!DOCTYPE html>
<html lang="en" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DevCard - Instant Developer Profile Card Generator</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    colors: {
                        cyberpunk: { bg: '#0f051d', card: '#1a0b2e', neon: '#00ffcc' },
                        minimal: { bg: '#121212', card: '#1e1e1e', neon: '#ffffff' },
                        pastel: { bg: '#fdf2f8', card: '#ffffff', neon: '#ec4899' }
                    }
                }
            }
        }
    </script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>
</head>
<body class="bg-gray-950 text-gray-100 min-h-screen font-sans transition-colors duration-300">

    <header class="border-b border-gray-800 p-4 flex justify-between items-center max-w-6xl mx-auto">
        <div class="flex items-center space-x-2">
            <i class="fa-solid fa-id-card text-emerald-400 text-2xl"></i>
            <span class="text-xl font-bold tracking-wider bg-gradient-to-r from-emerald-400 to-cyan-400 bg-clip-text text-transparent">DevCard.io</span>
        </div>
        <div class="text-sm text-gray-400">Full-Stack App with Python FastAPI</div>
    </header>

    <main class="max-w-6xl mx-auto p-4 md:p-8 grid grid-cols-1 md:grid-cols-2 gap-8 items-start">
        
        <section class="bg-gray-900 border border-gray-800 p-6 rounded-2xl shadow-xl space-y-4">
            <h2 class="text-lg font-semibold text-emerald-400 border-b border-gray-800 pb-2"><i class="fa-solid fa-pen-to-square mr-2"></i>Customize Your Card</h2>
            
            <div>
                <label class="block text-xs uppercase text-gray-400 font-semibold mb-1">Full Name</label>
                <input type="text" id="inputName" placeholder="e.g. Alex Smith" class="w-full bg-gray-950 border border-gray-800 rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:border-emerald-400 transition" oninput="updateCard()">
            </div>

            <div>
                <label class="block text-xs uppercase text-gray-400 font-semibold mb-1">Professional Title</label>
                <input type="text" id="inputTitle" placeholder="e.g. Full Stack Developer" class="w-full bg-gray-950 border border-gray-800 rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:border-emerald-400 transition" oninput="updateCard()">
            </div>

            <div>
                <label class="block text-xs uppercase text-gray-400 font-semibold mb-1">Short Bio</label>
                <textarea id="inputBio" rows="2" placeholder="Building cool web apps & open source tools." class="w-full bg-gray-950 border border-gray-800 rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:border-emerald-400 transition" oninput="updateCard()"></textarea>
            </div>

            <div>
                <label class="block text-xs uppercase text-gray-400 font-semibold mb-1">Skills (Comma separated)</label>
                <input type="text" id="inputSkills" placeholder="React, Python, Tailwind, FastAPI" class="w-full bg-gray-950 border border-gray-800 rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:border-emerald-400 transition" oninput="updateCard()">
            </div>

            <div class="grid grid-cols-2 gap-4">
                <div>
                    <label class="block text-xs uppercase text-gray-400 font-semibold mb-1">GitHub Username</label>
                    <input type="text" id="inputGithub" placeholder="username" class="w-full bg-gray-950 border border-gray-800 rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:border-emerald-400 transition" oninput="updateCard()">
                </div>
                <div>
                    <label class="block text-xs uppercase text-gray-400 font-semibold mb-1">LinkedIn Username</label>
                    <input type="text" id="inputLinkedin" placeholder="username" class="w-full bg-gray-950 border border-gray-800 rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:border-emerald-400 transition" oninput="updateCard()">
                </div>
            </div>

            <div>
                <label class="block text-xs uppercase text-gray-400 font-semibold mb-1">Select Theme Style</label>
                <select id="inputTheme" class="w-full bg-gray-950 border border-gray-800 rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:border-emerald-400 transition" onchange="updateTheme()">
                    <option value="cyberpunk">Cyberpunk Neon</option>
                    <option value="minimal">Minimal Dark</option>
                    <option value="pastel">Soft Pastel</option>
                </select>
            </div>

            <div class="flex gap-3 pt-2">
                <button onclick="downloadCard()" class="flex-1 bg-emerald-500 hover:bg-emerald-600 text-gray-950 font-bold py-2.5 px-3 rounded-lg text-xs transition shadow-lg shadow-emerald-500/20"><i class="fa-solid fa-download mr-1"></i>Download PNG</button>
                <button onclick="saveCardData()" class="flex-1 bg-cyan-500 hover:bg-cyan-600 text-gray-950 font-bold py-2.5 px-3 rounded-lg text-xs transition shadow-lg shadow-cyan-500/20"><i class="fa-solid fa-cloud-arrow-up mr-1"></i>Save to Server</button>
            </div>
            <div id="alertBox" class="text-xs text-emerald-400 font-medium text-center hidden pt-1"></div>
        </section>

        <section class="flex flex-col items-center justify-center space-y-4">
            <h3 class="text-sm uppercase tracking-widest text-gray-400 font-medium"><i class="fa-solid fa-eye mr-2"></i>Live Realtime Preview</h3>
            
            <div id="captureCard" class="w-full max-w-md p-8 rounded-3xl shadow-2xl transition-all duration-300 relative overflow-hidden border border-gray-800" style="background: #1a0b2e;">
                <div class="absolute top-0 right-0 p-4 opacity-10 text-6xl font-black pointer-events-none">&lt;/&gt;</div>
                
                <div class="flex items-center space-x-4 mb-6">
                    <div class="w-16 h-16 rounded-full bg-gradient-to-tr from-emerald-400 to-cyan-500 flex items-center justify-center text-gray-950 text-2xl font-black shadow-md" id="previewAvatar">AS</div>
                    <div>
                        <h4 class="text-xl font-bold tracking-tight text-white" id="previewName">Alex Smith</h4>
                        <p class="text-xs font-medium text-emerald-400" id="previewTitle">Full Stack Developer</p>
                    </div>
                </div>

                <p class="text-sm text-gray-300 mb-6 leading-relaxed" id="previewBio">Building cool web apps & open source tools.</p>

                <div class="mb-6">
                    <div class="text-[10px] uppercase font-bold tracking-wider text-gray-400 mb-2">Tech Stack</div>
                    <div class="flex flex-wrap gap-2" id="previewSkills">
                        <span class="text-xs bg-gray-900 border border-gray-800 text-emerald-400 px-3 py-1 rounded-full font-medium">React</span>
                        <span class="text-xs bg-gray-900 border border-gray-800 text-emerald-400 px-3 py-1 rounded-full font-medium">Python</span>
                    </div>
                </div>

                <div class="flex items-center space-x-4 pt-4 border-t border-gray-800/60 text-sm text-gray-400">
                    <span id="githubLink" class="hidden items-center space-x-1 hover:text-white transition"><i class="fa-brands fa-github"></i> <span id="textGithub"></span></span>
                    <span id="linkedinLink" class="hidden items-center space-x-1 hover:text-white transition"><i class="fa-brands fa-linkedin"></i> <span id="textLinkedin"></span></span>
                </div>
            </div>
        </section>

    </main>

    <script>
        function updateCard() {
            const name = document.getElementById('inputName').value || "Alex Smith";
            const title = document.getElementById('inputTitle').value || "Full Stack Developer";
            const bio = document.getElementById('inputBio').value || "Building cool web apps & open source tools.";
            const skillsRaw = document.getElementById('inputSkills').value || "React, Python, Tailwind, FastAPI";
            const github = document.getElementById('inputGithub').value.trim();
            const linkedin = document.getElementById('inputLinkedin').value.trim();

            document.getElementById('previewName').innerText = name;
            document.getElementById('previewTitle').innerText = title;
            document.getElementById('previewBio').innerText = bio;

            // Avatar Initials
            const initials = name.split(" ").map(n => n[0]).join("").toUpperCase().substring(0, 2);
            document.getElementById('previewAvatar').innerText = initials || "DS";

            // Skills Pills
            const skillsContainer = document.getElementById('previewSkills');
            skillsContainer.innerHTML = "";
            skillsRaw.split(',').forEach(skill => {
                if(skill.trim()) {
                    const span = document.createElement('span');
                    span.className = "text-xs bg-gray-900 border border-gray-800 text-emerald-400 px-3 py-1 rounded-full font-medium";
                    span.innerText = skill.trim();
                    skillsContainer.appendChild(span);
                }
            });

            // Social Handles
            const ghContainer = document.getElementById('githubLink');
            if(github) {
                ghContainer.classList.remove('hidden');
                ghContainer.classList.add('flex');
                document.getElementById('textGithub').innerText = github;
            } else {
                ghContainer.classList.add('hidden');
                ghContainer.classList.remove('flex');
            }

            const liContainer = document.getElementById('linkedinLink');
            if(linkedin) {
                liContainer.classList.remove('hidden');
                liContainer.classList.add('flex');
                document.getElementById('textLinkedin').innerText = linkedin;
            } else {
                liContainer.classList.add('hidden');
                liContainer.classList.remove('flex');
            }
        }

        function updateTheme() {
            const theme = document.getElementById('inputTheme').value;
            const card = document.getElementById('captureCard');
            
            if(theme === 'cyberpunk') {
                card.style.background = '#1a0b2e';
                card.style.color = '#f3f4f6';
                card.style.borderColor = '#2d1b4e';
            } else if(theme === 'minimal') {
                card.style.background = '#18181b';
                card.style.color = '#f3f4f6';
                card.style.borderColor = '#27272a';
            } else if(theme === 'pastel') {
                card.style.background = '#ffffff';
                card.style.color = '#1f2937';
                card.style.borderColor = '#f3f4f6';
            }
        }

        function downloadCard() {
            const cardElement = document.getElementById('captureCard');
            html2canvas(cardElement, { scale: 2, backgroundColor: null }).then(canvas => {
                const link = document.createElement('a');
                link.download = 'dev-card.png';
                link.href = canvas.toDataURL('image/png');
                link.click();
            });
        }

        async function saveCardData() {
            const data = {
                name: document.getElementById('inputName').value || "Alex Smith",
                title: document.getElementById('inputTitle').value || "Full Stack Developer",
                bio: document.getElementById('inputBio').value || "Building cool web apps...",
                skills: document.getElementById('inputSkills').value.split(',').map(s => s.trim()),
                github: document.getElementById('inputGithub').value,
                linkedin: document.getElementById('inputLinkedin').value,
                theme: document.getElementById('inputTheme').value
            };

            try {
                const response = await fetch('/api/save-card', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(data)
                });
                const result = await response.json();
                const alertBox = document.getElementById('alertBox');
                alertBox.innerText = `✓ ${result.message} (Total: ${result.total_saved})`;
                alertBox.classList.remove('hidden');
                setTimeout(() => alertBox.classList.add('hidden'), 4000);
            } catch (err) {
                alert("Server error while saving!");
            }
        }
    </script>
</body>
</html>
    """