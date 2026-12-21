# TATHYA – Is that news real or fake?

A small full-stack website: Node.js + Express backend, plain HTML/CSS/JS frontend.

## Run it

```bash
npm install
cp .env.example .env      # Windows: copy .env.example .env
npm start
```

Open http://localhost:3000

## Two modes

- **Basic check (no setup):** works for pasted text, links and .docx files. It only looks at how the story is written (forward-to-everyone wording, ALL CAPS, "100% true", no named source...). It cannot confirm facts, and the result says so.
- **AI check (recommended):** put your `ANTHROPIC_API_KEY` in `.env`. Then verdicts come from Claude, and screenshots (JPEG/PNG) and PDFs can be checked too. Set `USE_WEB_SEARCH=true` to let it search the web while checking (needs web search enabled on your API account).

## Folder structure

```
tathya/
├── package.json
├── server.js            backend: login, history, /api/analyze
├── .env.example         copy to .env
├── .gitignore
├── README.md
├── data/                created automatically (users.json, history.json)
└── public/
    ├── index.html  about.html  analyze.html  login.html
    ├── css/style.css
    └── js/  main.js  home.js  analyze.js  login.js
```

## Notes

- Accounts and history are stored in `data/*.json` (fine for a college project; use a real database for production).
- Passwords are hashed (scrypt). Sessions are signed HttpOnly cookies.
- For deployment set `NODE_ENV=production` (adds the Secure cookie flag, needs HTTPS) and a long random `SESSION_SECRET`.
