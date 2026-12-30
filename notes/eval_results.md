# Evaluation results

20 questions · k=4 · LLM: ollama

| Mode | Retrieval hit@k | Answer correct | Answers with invented numbers |
|---|---|---|---|
| semantic | 83% (15/18) | 53% (10/19) | 0% (0/20) |
| hybrid | 83% (15/18) | 47% (9/19) | 0% (0/20) |

## Per question

| # | Lang | Type | Question | semantic retrieval | semantic answer | hybrid retrieval | hybrid answer |
|---|---|---|---|---|---|---|---|
| 1 | en | rule | What is the age limit for the MEXT research student scholarship? | ✅ | ✅ | ✅ | ✅ |
| 2 | en | rule | What is the age limit for MEXT undergraduate students? | ✅ | ✅ | ✅ | ✅ |
| 3 | en | date | When is the application period for the Aizu master's program, autumn 2027? | ✅ | ✅ | ✅ | ✅ |
| 4 | en | date | When are the Aizu master's admission results announced? | ✅ | ✅ | ✅ | ✅ |
| 5 | en | number | What is the minimum IELTS score for the Aizu master's program? | ❌ | ❌ | ❌ | ❌ |
| 6 | en | document | What document from a professor is required to apply to the Aizu master's? | ✅ | ✅ | ✅ | ❌ |
| 7 | en | not_in_docs | What is the application deadline for Harvard University? | - | ✅ | - | ✅ |
| 8 | fr | rule | Quelle est la limite d'âge pour la bourse MEXT en tant qu'étudiant chercheur ? | ✅ | ❌ | ✅ | ❌ |
| 9 | fr | date | Quand commence la période de candidature pour le master de l'université d'Aizu ? | ✅ | ❌ | ✅ | ❌ |
| 10 | fr | number | Quel score minimum en TOEIC faut-il pour le master d'Aizu ? | ✅ | ❌ | ✅ | ❌ |
| 11 | fr | document | Les traductions des documents doivent-elles être faites par un traducteur assermenté ? | ✅ | ✅ | ✅ | ✅ |
| 12 | fr | rule | Combien de temps à l'avance faut-il arriver à l'entretien Campus France ? | ✅ | ✅ | ✅ | ✅ |
| 13 | fr | rule | Que se passe-t-il en cas d'absence non justifiée à l'entretien Campus France ? | ✅ | ✅ | ✅ | ✅ |
| 14 | fr | not_in_docs | Quel est le montant de la bourse Eiffel ? | - | ❌ | - | ❌ |
| 15 | ar | rule | ما هو الحد الأقصى للسن في منحة MEXT؟ | ✅ | ❌ | ✅ | ❌ |
| 16 | ar | date | متى تُعلن نتائج القبول في ماجستير جامعة آيزو؟ | ❌ | ❌ | ❌ | ❌ |
| 17 | ar | number | ما هو الحد الأدنى لدرجة IELTS للقبول في ماجستير جامعة آيزو؟ | ✅ | ❌ | ✅ | ❌ |
| 18 | ar | date | ما هو آخر أجل لإتمام التسجيل في جامعة آيزو؟ | ❌ | ❌ | ❌ | ❌ |
| 19 | ar | document | ما هي الوثائق التي يجب ترجمتها لملف Campus France؟ | ✅ | - | ✅ | - |
| 20 | ar | rule | كم من الوقت قبل مقابلة Campus France يجب أن أصل؟ | ✅ | ✅ | ✅ | ✅ |
