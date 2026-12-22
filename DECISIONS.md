# Technical decisions

Record every agreed decision here: what we chose, what we rejected, and why.
Status: Proposed / Decided / Open.

| ID | Decision | Chosen | Alternatives | Reason | Status |
|----|----------|--------|--------------|--------|--------|
| D01 | API framework | FastAPI (Python 3.11) | Django, Flask, Node.js | ML code is Python; async; auto docs | Proposed |
| D02 | Background jobs | Celery + Redis | Arq/RQ, BackgroundTasks, Kafka | Retries, persistence, independent scaling | Proposed |
| D03 | Database | PostgreSQL | MongoDB, MySQL | Relational data, transactions | Proposed |
| D04 | Vector search | pgvector | Qdrant, FAISS | One database for the MVP | Proposed |
| D05 | Keyword search | Postgres full-text | OpenSearch | No extra service for the MVP | Proposed |
| D06 | File storage | MinIO (dev), S3 (prod) | DB blobs, local disk | DB stores paths only | Proposed |
| D07 | Model serving | Separate FastAPI model service | Triton, in-process | Scale ML independently | Proposed |
| D08 | Auth | JWT | Server sessions | Stateless, standard | Proposed |
| D09 | Architecture | Modular monolith + workers + model service | Microservices | Less overhead | Proposed |
| D10 | Multilingual models | XLM-RoBERTa + multilingual embeddings | Translate to English | Needs ML team input | Open |
| D11 | OCR engine | PaddleOCR or EasyOCR | Tesseract | Test on Hindi/Marathi samples | Open |
| D12 | Frontend stack | React/Next.js + TypeScript | Vue, Angular | Frontend team to confirm | Open |
