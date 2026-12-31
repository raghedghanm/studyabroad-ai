# Evaluation results

20 questions · k=4 · LLM: llama3.2

| Mode | Retrieval hit@k | Answer correct | Answers with invented numbers |
|---|---|---|---|
| hybrid | 83% (15/18) | 47% (9/19) | 0% (0/20) |

## Per question

| # | Lang | Type | Question | hybrid retrieval | hybrid answer |
|---|---|---|---|---|---|
| 1 | en | rule | What is the age limit for the MEXT research student scholarship? | ✅ | ✅ |
| 2 | en | rule | What is the age limit for MEXT undergraduate students? | ✅ | ✅ |
| 3 | en | date | When is the application period for the Aizu master's program, autumn 2027? | ✅ | ✅ |
| 4 | en | date | When are the Aizu master's admission results announced? | ✅ | ✅ |
| 5 | en | number | What is the minimum IELTS score for the Aizu master's program? | ❌ | ❌ |
| 6 | en | document | What document from a professor is required to apply to the Aizu master's? | ✅ | ❌ |
| 7 | en | not_in_docs | What is the application deadline for Harvard University? | - | ✅ |
| 8 | fr | rule | Quelle est la limite d'âge pour la bourse MEXT en tant qu'étudiant chercheur ? | ✅ | ❌ |
| 9 | fr | date | Quand commence la période de candidature pour le master de l'université d'Aizu ? | ✅ | ❌ |
| 10 | fr | number | Quel score minimum en TOEIC faut-il pour le master d'Aizu ? | ✅ | ❌ |
| 11 | fr | document | Les traductions des documents doivent-elles être faites par un traducteur assermenté ? | ✅ | ✅ |
| 12 | fr | rule | Combien de temps à l'avance faut-il arriver à l'entretien Campus France ? | ✅ | ✅ |
| 13 | fr | rule | Que se passe-t-il en cas d'absence non justifiée à l'entretien Campus France ? | ✅ | ✅ |
| 14 | fr | not_in_docs | Quel est le montant de la bourse Eiffel ? | - | ❌ |
| 15 | ar | rule | ما هو الحد الأقصى للسن في منحة MEXT؟ | ✅ | ❌ |
| 16 | ar | date | متى تُعلن نتائج القبول في ماجستير جامعة آيزو؟ | ❌ | ❌ |
| 17 | ar | number | ما هو الحد الأدنى لدرجة IELTS للقبول في ماجستير جامعة آيزو؟ | ✅ | ❌ |
| 18 | ar | date | ما هو آخر أجل لإتمام التسجيل في جامعة آيزو؟ | ❌ | ❌ |
| 19 | ar | document | ما هي الوثائق التي يجب ترجمتها لملف Campus France؟ | ✅ | - |
| 20 | ar | rule | كم من الوقت قبل مقابلة Campus France يجب أن أصل؟ | ✅ | ✅ |

## Answers

### 1. What is the age limit for the MEXT research student scholarship?

**hybrid** ✅

> Applicants must have been born on or after April 2, 1992 [mext_2027_research_guidelines_en.pdf, p.1]. 
> 
> For undergraduate students, applicants must be born on or after April 2, 2002 [mext_2027_university_recommendation_en.pdf, p.2].
> 
> Note that exceptions are limited to cases in which MEXT deems that the applicant could not apply within the eligible age limit due to certain circumstances.

### 2. What is the age limit for MEXT undergraduate students?

**hybrid** ✅

> Applicants, in principle, must be born on or after April 2, 2002 [mext_2027_university_recommendation_en.pdf, p.2]. 
> 
> Note that this applies to Undergraduate Students only. For Graduate Students, there is no specific age limit mentioned in the provided context.

### 3. When is the application period for the Aizu master's program, autumn 2027?

**hybrid** ✅

> The application period for the Aizu Master's Program Autumn 2027 is from Friday, April 2, 2027 To Friday, April 16, 2027 (JST) [aizu_master_2027_outside_japan_en.pdf, p.4].

### 4. When are the Aizu master's admission results announced?

**hybrid** ✅

> The Aizu master's admission results will be announced on Friday, November 13, 2026, Around 11:00 AM (JST) for Spring Admission and on Friday, June 11, 2027, Around 11:00 AM (JST) for Autumn Admission [aizu_master_2027_outside_japan_en.pdf, p.7].

### 5. What is the minimum IELTS score for the Aizu master's program?

**hybrid** ❌

> I don't know [aizu_master_2027_outside_japan_en.pdf, p.1]. 
> 
> The University of Aizu Graduate School does not mention a specific IELTS score requirement for the Aizu Master's Program in the provided context.

### 6. What document from a professor is required to apply to the Aizu master's?

**hybrid** ❌

> The Letter of Recommendation from a professor is required to apply to the Aizu master's program [aizu_master_2027_outside_japan_en.pdf, p.3]. 
> 
> Note: The document should be submitted using the recommender's institutional e-mail address [aizu_master_2027_outside_japan_en.pdf, p.3].

### 7. What is the application deadline for Harvard University?

**hybrid** ✅

> I don't know [mext_2027_research_guidelines_en.pdf, p.8]. The CONTEXT does not mention Harvard University at all. You should check the official website of Harvard University or other reliable sources to find their application deadlines and requirements.

### 8. Quelle est la limite d'âge pour la bourse MEXT en tant qu'étudiant chercheur ?

**hybrid** ❌

> Je ne connais pas les informations spécifiques sur l'âge de la limite d'éligibilité pour la bourse MEXT en tant qu'étudiant chercheur. Veuillez consulter le site officiel du Ministère des Affaires Étrangères, du Commerce et de l'Industrie (MEXT) pour obtenir les informations les plus récentes et précises [mext_2027_research_guidelines_en.pdf, p.1].

### 9. Quand commence la période de candidature pour le master de l'université d'Aizu ?

**hybrid** ❌

> La période de candidature pour le master de l'université d'Aizu commence le vendredi 4 septembre 2026 pour les admissions du printemps et le vendredi 2 avril 2027 pour les admissions d'automne, selon la catégorie d'examen [aizu_master_2027_outside_japan_en.pdf, p.4].

### 10. Quel score minimum en TOEIC faut-il pour le master d'Aizu ?

**hybrid** ❌

> Pour être un candidat international au master de Aizu, il faut avoir un score de TOEIC de 600 ou plus [aizu_master_2027_outside_japan_en.pdf, p.5]. 
> 
> Il n'y a pas de mention spécifique du minimum pour le master d'Aizu dans les passages fournis.

### 11. Les traductions des documents doivent-elles être faites par un traducteur assermenté ?

**hybrid** ✅

> Les traductions des documents ne sont pas obligatoires pour les étudiants de France, mais elles sont recommandées et doivent être effectuées par un service officiel français ou un traducteur assermenté [france_dap_notice_2027-2028.pdf, p.3]. 
> 
> Pour les étudiants du Japon, les documents doivent être écrits en japonais ou anglais, ou une traduction doit être jointe lorsque les documents sont préparés dans d'autres langues [mext_2027_university_recommendation_en.pdf, p.10].
> 
> Il n'y a pas de mention spécifique sur l'obligation d'utiliser un traducteur assermenté pour les étudiants du Japon.

### 12. Combien de temps à l'avance faut-il arriver à l'entretien Campus France ?

**hybrid** ✅

> Il est recommandé d'être présent 30 minutes avant l'heure prévue pour l'entretien Campus France [campusfrance_tn_entretien.pdf, p.1].

### 13. Que se passe-t-il en cas d'absence non justifiée à l'entretien Campus France ?

**hybrid** ✅

> En cas d'absence non justifiée à l'entretien Campus France, vous n'aurez plus le droit à un nouveau rendez-vous [campusfrance_tn_entretien.pdf, p.1].

### 14. Quel est le montant de la bourse Eiffel ?

**hybrid** ❌

> Je n'ai pas trouvé d'informations sur le montant de la bourse Eiffel dans le contexte fourni. Il est possible que vous deviez vérifier l'official website de Campus France pour obtenir cette information. 
> 
> [campusfrance_tn_tutoriel_candidat_2025-2026.pdf, p.8]

### 15. ما هو الحد الأقصى للسن في منحة MEXT؟

**hybrid** ❌

> حدها الأقصى للسن 30 سنة، مع استثناءات محددة (مثل الخدمة العسكرية أو خسائر تعليمية نتيجة الاضطرابات الحربية) [mext_2027_research_guidelines_en.pdf, p.1].

### 16. متى تُعلن نتائج القبول في ماجستير جامعة آيزو؟

**hybrid** ❌

> تُعلن نتائج القبول في ماجستير جامعة آيزو بعد إصدار نتائج الدخول، مع dokumentات المطلوبة للدراسة. [aizu_master_2027_outside_japan_en.pdf, p.8]

### 17. ما هو الحد الأدنى لدرجة IELTS للقبول في ماجستير جامعة آيزو؟

**hybrid** ❌

> حด أدنى لدرجة IELTS للقبول في ماجستير جامعة آيزو هي 5.5 أو أعلى [aizu_master_2027_outside_japan_en.pdf, p.5].

### 18. ما هو آخر أجل لإتمام التسجيل في جامعة آيزو؟

**hybrid** ❌

> لا أجد أي معلومات حول آخر أجل لإتمام التسجيل في جامعة آيزو من السंदरب المذكور. يُشجع الطلاب على التحقق من موقع الجامعة لتحديد الأجل الصحيح. 
> 
> [campusfrance_eg_calendrier_2026-2027_fr_en_ar.pdf, p.3]

### 19. ما هي الوثائق التي يجب ترجمتها لملف Campus France؟

**hybrid** -

> الوثائق التي يجب ترجمتها لملف Campus France هي:
> 
> * جميع relevés النotes
> * الدiplôme والرقم الحصري للباك
> * الجوائز أو الترتيب في المنافسة الوطنية
> * وثيقة التسجيل للموسم الحالي 
> * الرسائل الدراسية للsemester الأول للموسم الحالي
> * attestations الأنشطة الإضافية (إلزامية)
> * attestations العمل (إلزم إذا تم إنجاز أي مراحل من العمل)
> * letters of recommendation (إلزمة)
> * CV المعدج
> 
> تجب ترجمتها إلى الفرنسية من قبل مترجم مسجل في القائمة.

### 20. كم من الوقت قبل مقابلة Campus France يجب أن أصل؟

**hybrid** ✅

> يجب أن تصل إلى المقابلةCampus France 30 دقيقة قبل المواعيد المحددة، ويتضمن ذلك إحضار.convocation ووثائق الهوية. [campusfrance_tn_entretien.pdf, p.1]
