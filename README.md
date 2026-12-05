# MADAR | مَدار

منصة دراسية مستقلة وغير رسمية لطلاب التمريض، السنة الأولى، الفصل الأول – الجامعة الإسلامية بغزة.

## Deployment
Vercel (Hobby), Other framework, output `site`, no build, no environment variables.

## Local preview
`python -m http.server 8000 --directory site`

## Edit content
Edit `source/curriculum.json` and `source/template.html`, then run `python source/build.py` and commit the generated `site/index.html`.

The content is a study aid requiring academic review, not an official university publication. Student progress remains local. No original university PDFs are distributed.
