# Evaluation results

20 questions · k=4 · LLM: qwen2.5:3b

| Mode | Retrieval hit@k | Answer correct | Answers with invented numbers |
|---|---|---|---|
| hybrid | 83% (15/18) | 68% (13/19) | 5% (1/20) |

## Per question

| # | Lang | Type | Question | hybrid retrieval | hybrid answer |
|---|---|---|---|---|---|
| 1 | en | rule | What is the age limit for the MEXT research student scholarship? | ✅ | ✅ |
| 2 | en | rule | What is the age limit for MEXT undergraduate students? | ✅ | ❌ |
| 3 | en | date | When is the application period for the Aizu master's program, autumn 2027? | ✅ | ✅ |
| 4 | en | date | When are the Aizu master's admission results announced? | ✅ | ✅ |
| 5 | en | number | What is the minimum IELTS score for the Aizu master's program? | ❌ | ❌ |
| 6 | en | document | What document from a professor is required to apply to the Aizu master's? | ✅ | ✅ |
| 7 | en | not_in_docs | What is the application deadline for Harvard University? | - | ✅ |
| 8 | fr | rule | Quelle est la limite d'âge pour la bourse MEXT en tant qu'étudiant chercheur ? | ✅ | ✅ |
| 9 | fr | date | Quand commence la période de candidature pour le master de l'université d'Aizu ? | ✅ | ❌ |
| 10 | fr | number | Quel score minimum en TOEIC faut-il pour le master d'Aizu ? | ✅ | ✅ |
| 11 | fr | document | Les traductions des documents doivent-elles être faites par un traducteur assermenté ? | ✅ | ✅ |
| 12 | fr | rule | Combien de temps à l'avance faut-il arriver à l'entretien Campus France ? | ✅ | ✅ |
| 13 | fr | rule | Que se passe-t-il en cas d'absence non justifiée à l'entretien Campus France ? | ✅ | ✅ |
| 14 | fr | not_in_docs | Quel est le montant de la bourse Eiffel ? | - | ✅ |
| 15 | ar | rule | ما هو الحد الأقصى للسن في منحة MEXT؟ | ✅ | ✅ |
| 16 | ar | date | متى تُعلن نتائج القبول في ماجستير جامعة آيزو؟ | ❌ | ❌ |
| 17 | ar | number | ما هو الحد الأدنى لدرجة IELTS للقبول في ماجستير جامعة آيزو؟ | ✅ | ❌ |
| 18 | ar | date | ما هو آخر أجل لإتمام التسجيل في جامعة آيزو؟ | ❌ | ❌ |
| 19 | ar | document | ما هي الوثائق التي يجب ترجمتها لملف Campus France؟ | ✅ | - |
| 20 | ar | rule | كم من الوقت قبل مقابلة Campus France يجب أن أصل؟ | ✅ | ✅ |

## Answers

### 1. What is the age limit for the MEXT research student scholarship?

**hybrid** ✅

> [mext_2027_research_guidelines_en.pdf, p.1] Applicants must have been born on or after April 2, 1992.
> [mext_2027_university_recommendation_en.pdf, p.2] Undergraduate Students: Applicants, in principle, must be born on or after April 2, 2002.

### 2. What is the age limit for MEXT undergraduate students?

**hybrid** ❌

> [mext_2027_research_guidelines_en.pdf, p.1] Undergraduate Students are in principle required to be born on or after April 2, 1992.

### 3. When is the application period for the Aizu master's program, autumn 2027?

**hybrid** ✅

> [aizu_master_2027_outside_japan_en.pdf, p.7] The application period for the AY 2027 Autumn Admission (Exam Category Code: 2272) is From Friday, April 2, 2027 To Friday, April 16, 2027 (JST).

### 4. When are the Aizu master's admission results announced?

**hybrid** ✅

> [aizu_master_2027_outside_japan_en.pdf, p.7] Friday, November 13, 2026, Around 11:00 AM (JST) for Exam Category Code: 2271.
> Friday, June 11, 2027, Around 11:00 AM (JST) for Exam Category Code: 2272.

### 5. What is the minimum IELTS score for the Aizu master's program?

**hybrid** ❌

> The context does not provide information about the minimum IELTS score requirement for the Aizu Master's Program. Please check the official website of University of Aizu Graduate School for this information. [aizu_master_2027_outside_japan_en.pdf, p.10]

### 6. What document from a professor is required to apply to the Aizu master's?

**hybrid** ✅

> [aizu_master_2027_outside_japan_en.pdf, p.4] An applicant must describe contents of the research in English they plan to conduct after entering the master's program on the provided form and attach a copy of an e-mail that verifies their agreement with the expected research advisor if not able to obtain a seal or signature from them remotely. Therefore, [aizu_master_2027_outside_japan_en.pdf, p.3] is the document required from a professor as it mentions submitting a letter of recommendation by the recommender using their institutional email address.

### 7. What is the application deadline for Harvard University?

**hybrid** ✅

> The question about Harvard University does not align with any information provided in the given context. The context mentions specific deadlines and procedures related to Japanese universities and research applications. It does not provide details for foreign institutions like Harvard. Please check the official website of Harvard or relevant international application guidelines for accurate information. [aizu_master_2027_outside_japan_en.pdf, p.3]

### 8. Quelle est la limite d'âge pour la bourse MEXT en tant qu'étudiant chercheur ?

**hybrid** ✅

> [mext_2027_university_recommendation_en.pdf, p.9] La limite d’âge pour les étudiants chercheurs dans le cadre de la bourse MEXT est de naître le 2 avril 1992 ou après.

### 9. Quand commence la période de candidature pour le master de l'université d'Aizu ?

**hybrid** ❌

> [aizu_master_2027_outside_japan_en.pdf, p.7] La période de candidature commence le vendredi 4 septembre 2026 (JST) et se termine le vendredi 18 septembre 2026 (JST) pour l'examen d'entrée pour la rentrée 2027 printemps.

### 10. Quel score minimum en TOEIC faut-il pour le master d'Aizu ?

**hybrid** ✅

> [aizu_master_2027_outside_japan_en.pdf, p.5] Pour être un demandeur international, un score de TOEIC de 500 (TOEFL iBT: 40, IELTS: 3,5, Duolingo: 45) est nécessaire.
> [aizu_master_2027_outside_japan_en.pdf, p.5] Une note de 500 en TOEIC (TOEFL iBT: 40, IELTS: 3,5, Duolingo: 45) est requise pour être un demandeur international.

### 11. Les traductions des documents doivent-elles être faites par un traducteur assermenté ?

**hybrid** ✅

> [campusfrance_tn_tutoriel_parcours_2025-2026.pdf, p.3] Les traductions des documents doivent être faites par un traducteur assermenté selon les instructions données dans le tutoriel Campus France.

### 12. Combien de temps à l'avance faut-il arriver à l'entretien Campus France ?

**hybrid** ✅

> [campusfrance_tn_entretien.pdf, p.1] Il est important de vous présenter 30 minutes à l'avance lors de l'entretien avec Campus France.

### 13. Que se passe-t-il en cas d'absence non justifiée à l'entretien Campus France ?

**hybrid** ✅

> [campusfrance_tn_entretien.pdf, p.1] En cas d'absence non-justifiée, vous n'aurez plus le droit à un nouveau rendez-vous pour l'entretien avec Campus France.

### 14. Quel est le montant de la bourse Eiffel ?

**hybrid** ✅

> Je ne know pas [campusfrance_tn_tutoriel_candidat_2025-2026.pdf, p.11].

### 15. ما هو الحد الأقصى للسن في منحة MEXT؟

**hybrid** ✅

> [mext_2027_research_guidelines_en.pdf, p.1] حد أقصى للفئة العمرية للمكافآت المقدمة بواسطة مEXT هو أن يكون المتقدم ولد على الأقل في 2 أبريل من عام 1992.

### 16. متى تُعلن نتائج القبول في ماجستير جامعة آيزو؟

**hybrid** ❌

> لا يوجد إعلان صريح عن تاريخ إعلان النتائج في هذا الملف، لكن يمكن الرجوع إلى الموقع الإلكتروني للجامعة للاطلاع على المعلومات التفصيلية حول ذلك [aizu_master_2027_outside_japan_en.pdf, p.8].

### 17. ما هو الحد الأدنى لدرجة IELTS للقبول في ماجستير جامعة آيزو؟

**hybrid** ❌

> [aizu_master_2027_outside_japan_en.pdf, p.5] حد الادنى لدرجة IELTS للقبول في ماجستير جامعة آيزو هو 5.5.

### 18. ما هو آخر أجل لإتمام التسجيل في جامعة آيزو؟

**hybrid** ❌ · numbers not in sources: 30, 2027

> [aizu_master_2027_outside_japan_en.pdf, p.8] لا يوجد ذكر صريح لآخر أجل للتسجيل في جامعة آيزو، لكن من الممكن أن يتم تقديم الطلبات من خلال موقع Parcoursup حتى تاريخ 30 يونيو 2027 حسب ما ورد في [campusfrance_eg_calendrier_2026-2027_fr_en_ar.pdf, p.3].

### 19. ما هي الوثائق التي يجب ترجمتها لملف Campus France؟

**hybrid** -

> للترجمة في ملف Campus France، يجب تقديم جميع الأوراق التالية للترجمة لدى مدقق قانوني: [campusfrance_tn_tutoriel_parcours_2025-2026.pdf, p.5] و [campusfrance_tn_tutoriel_parcours_2025-2026.pdf, p.13].

### 20. كم من الوقت قبل مقابلة Campus France يجب أن أصل؟

**hybrid** ✅

> [campusfrance_tn_entretien.pdf, p.1] يجب الوصول مبكرًا بـ 30 دقيقة عن موعد المقابلة، وفقًا للتعليمات التي تقدم في الملحق "ce qu'il faut savoir" من ملف Campus France.
