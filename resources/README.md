# Academic References, Documents, and Links (`resources/`)

Each supported language has its own folder identified by its **ISO 639-3 code**, containing its **`REFERENCES.md`** file along with any openly redistributable PDFs or Markdown summaries:

```text
resources/
├── README.md
└── fon/
    ├── REFERENCES.md     # Citations, URLs/DOIs, and supported rules for Fongbe
    └── ...               # Open-access PDFs, Markdown notes, glossaries (optional)
```

## Guidelines for Adding Resources

1. **Prefer URLs / DOIs** inside `resources/<lang>/REFERENCES.md` whenever a resource is already hosted online (HAL, Zenodo, ACL Anthology, SIL, institutional archives).
2. **Copyright (public repository)**:
   - **Allowed in `resources/<lang>/`**: Open Access papers (CC-BY, CC0), freely redistributable official public documents, and original Markdown notes written by contributors.
   - **Do not commit copyrighted PDFs**: for publisher-copyrighted books or articles (e.g. Mouton de Gruyter, Rüdiger Köppe, commercial presses), add only the **bibliographic citation + URL/DOI** in `resources/<lang>/REFERENCES.md` or an original Markdown summary.
3. **File size**:
   - Keep committed files under **15 MB** (prefer `.pdf` or `.md` over `.docx`).
   - For larger files or audio datasets, host them on **Zenodo**, **Hugging Face**, or **GitHub Releases**, and link to them from `resources/<lang>/REFERENCES.md`.

## Recommended Naming Convention

```text
resources/<lang_code>/<author_or_org>_<year>_<short_title>.pdf
```

Example: `resources/fon/cenala_2008_alphabet_langues_nationales.pdf`
