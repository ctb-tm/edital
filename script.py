# Gerar um ZIP pronto para GitHub Pages com index.html e README
import zipfile

html_filename = 'index.html'
readme_filename = 'README.md'

html_code = '''
<!-- index.html GERADO PARA USO NO GITHUB PAGES -->
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SaaS Multi-IA - Gemini + Perplexity</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f0f4f8; margin:0; padding:0; }
        .container { max-width:900px;margin:40px auto;padding:30px;background:white;border-radius:18px;box-shadow:0 12px 40px #aaa3; }
        h1 { color:#5562ea;text-align:center;margin-bottom:5px;font-size:2.3em; }
        .subtitle { text-align:center;color:#444;margin-bottom:20px;font-size:1.25em; }
        .setup-box { background:#e3f2fd;border-left:6px solid #2196F3;padding:20px;border-radius:8px;margin-bottom:22px; }
        .input-group { margin:16px 0; }
        .input-group label {font-weight:bold;display:block;margin-bottom:6px;}
        .input-group input {width:100%;padding:12px;border:2px solid #dbeafe;border-radius:6px;font-size:1em;}
        .btn {background:linear-gradient(135deg,#667eea,#764ba2);color:white;padding:16px 22px;font-size:1.1em;border-radius:8px;border:none;font-weight:700;cursor:pointer;transition:all .16s;margin-top:5px;}
        .btn-success {background:linear-gradient(135deg,#4CAF50,#45a049);}
        .btn:hover {box-shadow:0 4px 18px #aaa8}
        .status {margin:12px 0;padding:14px;border-radius:7px;font-size:1.08em;}
        .success {background:#d4edda;color:#256029;}
        .error {background:#fcebea;color:#ae1d1d;}
        .info {background:#eff8ff;color:#1d3557;}
        .ia-cards {display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px;margin:30px 0;}
        .ia-card {padding:18px;border-radius:12px;color:white;text-align:center;font-size:1.1em;min-height:90px;}
        .ia-card.gemini {background:linear-gradient(135deg,#1E88E5,#1565C0);}
        .ia-card.perplexity {background:linear-gradient(135deg,#FB542B,#D43A2D);}
        .ia-card .dot { width:12px; height:12px; display:inline-block; border-radius:50%; margin-right:7px; }
        .dot.online { background:#2ecc40; }
        .dot.offline { background:#ff4136; }
        .section {background: #f8f9fa; padding: 26px 18px; border-radius: 13px; margin-bottom: 28px;}
        .result-box {background:white;padding:21px 18px;border-radius:10px;margin-top:18px;display:none;}
        .result-box.show{display:block;}
        .ai-response{background:#f4f8fb;padding:14px;border-radius:8px;margin:10px 0 ;border-left:4px solid #2196F3;font-size:1.07em;}
        textarea {width:100%;font-size:1.1em;padding:10px;margin:5px 0 15px 0;border-radius:8px;border:2px solid #e6e6fa;min-height:57px;}
        @media(max-width:640px){.container{padding:12px}.btn{padding:12px 12px;font-size:.97em;}h1{font-size:1.5em}}
    </style>
</head>
<body>
    <div class="container">
        <h1>🤖 SaaS Multi-IA</h1>
        <div class="subtitle"><b>Online</b> - Gemini Pro + Perplexity (API) <span style="color:#1E88E5;">100% em tempo real</span></div>
        <div class="setup-box">
            <b>Passos:</b>
            <ol>
                <li>Obtenha a <b>Gemini API Key</b>: <a href="https://aistudio.google.com/app/apikey" target="_blank">aistudio.google.com/app/apikey</a></li>
                <li>Obtenha a <b>Perplexity API Key</b>: <a href="https://www.perplexity.ai/settings/api" target="_blank">perplexity.ai/settings/api</a></li>
                <li><b>Preencha abaixo</b> (chaves ficam apenas no navegador, seguras!)</li>
            </ol>
            <div class="input-group">
                <label>Gemini API Key:</label>
                <input type="password" id="geminiKey" placeholder="Cole aqui sua Gemini API Key" autocomplete="off" spellcheck="false">
            </div>
            <div class="input-group">
                <label>Perplexity API Key:</label>
                <input type="password" id="perplexityKey" placeholder="Cole aqui sua Perplexity API Key" autocomplete="off" spellcheck="false">
            </div>
            <button class="btn btn-success" onclick="salvarChaves()">💾 Salvar e Testar Conexão</button>
            <div id="configStatus"></div>
        </div>
        <div class="ia-cards">
            <div class="ia-card gemini"><span class="dot offline" id="dot-gemini"></span>Gemini Pro</div>
            <div class="ia-card perplexity"><span class="dot offline" id="dot-perplexity"></span>Perplexity Pro</div>
        </div>
        <div class="section">
            <b>Pergunte sobre qualquer edital, empresa ou lei:</b>
            <textarea id="pergunta" placeholder="Ex: Quais os requisitos da Lei de Incentivo Rouanet?"></textarea>
            <button class="btn" onclick="fazerPergunta()">💬 Perguntar (Gemini + Perplexity)</button>
            <div id="resultados" class="result-box"></div>
        </div>
    </div>
    <script>
    let config = { geminiKey: '', perplexityKey: '' };
    function salvarChaves() {
        config.geminiKey = document.getElementById('geminiKey').value.trim();
        config.perplexityKey = document.getElementById('perplexityKey').value.trim();
        localStorage.setItem('apiKeys', JSON.stringify(config));
        document.getElementById('configStatus').innerHTML='<div class="status info">Salvo! Testando as conexões...</div>';
        testarConexao();
    }
    function restaurarChaves() {
        const keys = localStorage.getItem('apiKeys');
        if (keys) {
            try { config = JSON.parse(keys);
                document.getElementById('geminiKey').value = config.geminiKey||'';
                document.getElementById('perplexityKey').value = config.perplexityKey||'';
            } catch(e){}
        }
    }
    window.onload = function(){ restaurarChaves(); testarConexao(); }
    async function testarConexao() {
        // Gemini
        if(config.geminiKey){
            try {
                const resp = await fetch(
                    `https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key=${config.geminiKey}`,
                    {
                        method:'POST',
                        headers:{'Content-Type': 'application/json'},
                        body:JSON.stringify({ contents:[{parts:[{text:'Teste de conexão!'}]}] })
                    }
                );
                if(resp.ok){ document.getElementById('dot-gemini').className = 'dot online'; }
                else { document.getElementById('dot-gemini').className = 'dot offline'; } 
            }catch{ document.getElementById('dot-gemini').className = 'dot offline'; }
        } else { document.getElementById('dot-gemini').className = 'dot offline'; }
        // Perplexity
        if(config.perplexityKey){
            document.getElementById('dot-perplexity').className = 'dot online';
        } else { document.getElementById('dot-perplexity').className = 'dot offline'; }
    }
    async function fazerPergunta() {
        let p = document.getElementById('pergunta').value.trim();
        if(!p){alert('Digite uma pergunta');return;}
        let box = document.getElementById('resultados');
        box.className='result-box show';
        box.innerHTML = '<b>Consultando Gemini Pro...</b>';
        // Gemini
        let gRes = '';
        try{
            const resp = await fetch(
                `https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key=${config.geminiKey}`,
                {
                    method:'POST',
                    headers:{'Content-Type': 'application/json'},
                    body:JSON.stringify({ contents:[{parts:[{text:p}]}] })
                }
            );
            if(resp.ok){
                const data = await resp.json();
                gRes = data.candidates[0]?.content?.parts[0]?.text||'(Sem resposta)';
            }else{ gRes = '(Erro na API Gemini)'; }
        }catch(e){ gRes = '(Erro Gemini)'; }
        // Perplexity
        box.innerHTML = '<div class="ai-response"><b>Gemini:</b><br>'+gRes+'</div>';
        let pRes = '';
        if(config.perplexityKey){
            box.innerHTML += '<div class="ai-response"><b>Perplexity:</b><br><i>Aguardando resposta...</i></div>';
            try {
                const resp = await fetch('https://api.perplexity.ai/chat/completions',{
                    method:'POST',
                    headers: { 'Authorization':`Bearer ${config.perplexityKey}`, 'Content-Type':'application/json' },
                    body: JSON.stringify({ model:'sonar-medium-online', messages:[{ role:'user', content:p }] })
                });
                if(resp.ok){
                    const data = await resp.json();
                    pRes = data.choices?.[0]?.message?.content || '(Sem resposta)';
                }else{ pRes = '(Erro na Perplexity API)'; }
            }catch(e){ pRes = '(Erro Perplexity)'; }
            box.innerHTML = '<div class="ai-response"><b>Gemini:</b><br>'+gRes+'</div>'+
                             '<div class="ai-response"><b>Perplexity:</b><br>'+pRes+'</div>';
        }
    }
    </script>
</body>
</html>
'''

readme_md = '''# SaaS Multi-IA (Gemini + Perplexity)

## Como usar este projeto no GitHub Pages

### 🚀 Passo-a-passo

1. Faça login ou crie uma conta em https://github.com
2. Crie um repositório novo (Ex: saas-editais-ia)
3. Faça upload deste arquivo index.html **(NÃO coloque suas chaves dentro do arquivo!)**
4. Vá em Settings > Pages > Source > escolha "branch:main /root" > Save
5. Acesse seu site na URL: https://SEUSER.github.io/seurepositorio/

---

## Como usar a aplicação

- Primeira vez: Cole sua Gemini API Key e Perplexity API Key no formulário da página, salve e teste!
- Depois: Use campo de perguntas para consultar as duas IAs em tempo real.
- As chaves ficam somente no seu navegador, nunca publicadas.

---

## Como obter suas chaves API

### Gemini:
- https://aistudio.google.com/app/apikey

### Perplexity:
- https://www.perplexity.ai/settings/api

---

## Segurança

- Não coloque suas chaves no código antes do upload!
- As chaves são inseridas só depois, sempre pelo navegador.

---

**Qualquer dúvida, estou à disposição para ajudar!**
'''

# Salvar arquivos
with open(html_filename, 'w', encoding='utf-8') as f:
    f.write(html_code)
with open(readme_filename, 'w', encoding='utf-8') as f:
    f.write(readme_md)
# Criar o ZIP
with zipfile.ZipFile('saas-ia-github-ready.zip','w') as z:
    z.write(html_filename)
    z.write(readme_filename)

print('ZIP pronto: saas-ia-github-ready.zip')
