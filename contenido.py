# -*- coding: utf-8 -*-
"""Contenido del currículum de Fernanda Ramos, en español e inglés.

Fuente única para la página, el PDF y el Word. TODO sale del currículum que ella entregó: desde el 28 de nov de
2026, CV_Fernanda_Ramos_Asuntos_Regulatorios_3.pdf (la versión anterior era CV_Fernanda_Ramos_Spanish.pdf).
No se añadió ni un dato, ni una cifra, ni un logro. Lo que cambia es la forma:
 · los puestos van en femenino, como ella misma se nombra («Coordinadora», «Consultora», «auditora interna»);
 · el inglés es traducción fiel del español, sin agregar nada;
 · las competencias van agrupadas en renglones «rótulo: valores» para que un lector automático no pierda
   qué va con qué.
Siglas que no se expanden en inglés porque no hay una sola lectura segura: BPD, BPAD, CEMAR, LGSMP.
"""

DATOS = {
    "nombre": "Fernanda Ramos",
    "ciudad": "Ciudad de México",
    "tel": "+52 442 436 3203",
    "tel_href": "tel:+524424363203",
    "correo": "maferabe.1651@gmail.com",
    "linkedin": "linkedin.com/in/maria-ramos-a54b4311b",
    "linkedin_href": "https://www.linkedin.com/in/maria-ramos-a54b4311b",
}

ES = {
    "lang": "es",
    "titulo": "Asuntos Regulatorios",
    "bajada": "Químico Farmacéutico Biotecnólogo · Maestría en Gestión de la Calidad · Especialidad en Regulación Sanitaria (en curso)",
    "h_perfil": "Perfil profesional",
    "perfil": ("Especialista en Asuntos Regulatorios con 6 años de experiencia en la industria farmacéutica y de dispositivos médicos, "
               "enfocada en diseñar y ejecutar estrategias regulatorias que permiten llevar productos al mercado en cumplimiento con la "
               "normatividad mexicana. Gestiono el ciclo regulatorio completo ante COFEPRIS —registro sanitario y prórrogas, Comité de "
               "Moléculas Nuevas, farmacovigilancia y tecnovigilancia, publicidad e importación— para medicamentos (farmoquímicos, OTC, "
               "biológicos, biotecnológicos, herbolarios y vitamínicos), dispositivos médicos clase I, II y III, suplementos alimenticios, "
               "remedios herbolarios y cosméticos. Mi formación en sistemas de gestión de la calidad (BPM, BPD, ISO 9001, ISO 13485) y mi "
               "experiencia como auditora interna me permiten integrar la visión regulatoria con la de calidad. He coordinado la función "
               "regulatoria de un portafolio diverso y asesoro a las áreas comerciales, de distribución y marketing en el lanzamiento de "
               "productos. Conozco los requisitos de registro en LATAM y me comunico profesionalmente en inglés (C2) y alemán (B2)."),
    "h_comp": "Competencias clave",
    "comp": [
        ("Liderazgo y gestión", "estrategia regulatoria · coordinación de equipos multidisciplinarios · gestión de proyectos y plazos · asesoría a áreas comerciales y de marketing · relación con la autoridad sanitaria · comunicación intercultural"),
        ("Regulatorio", "COFEPRIS y VUCEM · registro sanitario y prórrogas · Comité de Moléculas Nuevas (CMN) · consultas de clasificación · permiso previo de importación · publicidad · farmacovigilancia y tecnovigilancia · FDA (21 CFR 820) · registro sanitario en LATAM"),
        ("Calidad y normatividad", "BPM, BPD, BPAD · ISO 9001, ISO 13485, ISO 19011 · LGS, RIS · NOM-241, NOM-240, NOM-220, NOM-137, NOM-073, NOM-072, NOM-248, NOM-251"),
        ("Productos", "medicamentos (OTC, farmoquímicos, biológicos, biotecnológicos, herbolarios, vitamínicos) · dispositivos médicos clase I, II y III · suplementos alimenticios · remedios herbolarios · cosméticos"),
    ],
    "h_exp": "Experiencia profesional",
    "exp": [
        {"puesto": "Regulatory Affairs Delivery Specialist", "empresa": "Freyr Life Sciences, S. de R.L. de C.V.", "fechas": "Jun 2024 – Actualidad",
         "area": "Firma global de consultoría regulatoria · Estrategia y cumplimiento regulatorio", "puntos": [
            "Diseño y ejecuto estrategias regulatorias para medicamentos farmoquímicos, herbolarios, biológicos y biotecnológicos, incluida la gestión ante el Comité de Moléculas Nuevas (CMN).",
            "Gestiono registros sanitarios y prórrogas de dispositivos médicos clase I, II y III, así como el cumplimiento regulatorio de suplementos alimenticios y cosméticos.",
            "Conduzco trámites ante COFEPRIS a través de VUCEM y doy seguimiento a las obligaciones de farmacovigilancia y tecnovigilancia (CEMAR).",
            "Asesoro en publicidad (LGSMP), importación y exportación de productos regulados.",
            "Acompaño a los equipos comerciales, de distribución y marketing en el lanzamiento de productos, asegurando su cumplimiento regulatorio.",
            "Realizo auditorías internas y contribuyo al mantenimiento del sistema de gestión de la calidad.",
        ]},
        {"puesto": "Coordinadora de Asuntos Regulatorios", "empresa": "Mino Labs, S.A. de C.V.", "fechas": "Feb 2023 – Jun 2024",
         "area": "Consultoría y estrategia regulatoria", "puntos": [
            "Coordiné la gestión regulatoria de un portafolio diverso: medicamentos (farmoquímicos, herbolarios y biológicos), dispositivos médicos clase I, II y III, suplementos alimenticios y cosméticos.",
            "Definí la ruta regulatoria de cada producto y gestioné los trámites ante COFEPRIS, incluidos los sometimientos al Comité de Moléculas Nuevas.",
            "Coordiné las actividades de farmacovigilancia y tecnovigilancia y realicé auditorías internas.",
            "Gestioné el cumplimiento en materia de publicidad y los trámites de importación y exportación.",
            "Asesoré a los equipos de lanzamiento, distribución y marketing para llevar productos al mercado en cumplimiento con la normatividad vigente.",
        ]},
        {"puesto": "Consultora Regulatoria Externa LATAM", "empresa": "Herbion International Inc. (EE. UU.)", "fechas": "Sep 2022 – Abr 2023",
         "area": "Fabricante de suplementos alimenticios y remedios herbolarios", "puntos": [
            "Elaboré el dossier de solicitud de registro sanitario de remedios herbolarios ante COFEPRIS, incluida la traducción técnica de la documentación.",
            "Revisé fórmulas cuali-cuantitativas y gestioné consultas de clasificación.",
            "Tramité permisos previos de importación de productos.",
            "Aseguré el cumplimiento de LGS, RIS, NOM-251, NOM-248 y NOM-072.",
        ]},
        {"puesto": "Analista de Asuntos Regulatorios y Aseguramiento de la Calidad", "empresa": "Truemed, S.A. de C.V.", "fechas": "Dic 2020 – Sep 2022",
         "area": "Fabricante de dispositivos médicos", "puntos": [
            "Como auditora interna, participé activamente en el proceso de certificación ISO 13485 de la empresa ante BSI Group.",
            "Gestioné registros sanitarios de dispositivos médicos y tecnovigilancia ante COFEPRIS, así como requisitos de FDA (21 CFR 820, Quality System Regulation).",
            "Aseguré el cumplimiento de NOM-241, NOM-240, NOM-073, ISO 9001, ISO 13485, ISO 19011, BPM y BPD.",
            "Di seguimiento y cierre a acciones correctivas mediante análisis de causa raíz (Ishikawa, 5 porqués); elaboré procedimientos normalizados de operación (PNO) y mapeos de procesos.",
            "Gestioné órdenes de producción, inspección de producto semiterminado y terminado, y liberación de lotes.",
        ]},
    ],
    "h_edu": "Formación académica",
    "edu": [
        ("Especialidad en Regulación Sanitaria de Medicamentos y Vacunas", "Universidad de la Salud (UNISA)", "Ene 2026 – Ene 2027 · en curso"),
        ("Maestría en Gestión de la Calidad", "Universidad del Valle de México", "2024"),
        ("Licenciatura: Químico Farmacéutico Biotecnólogo", "Universidad del Valle de México", "2019"),
    ],
    "h_cert": "Diplomados y certificaciones",
    "cert": [
        ("Diplomado en Regulación Sanitaria para la Industria Farmacéutica", "INEDUFARM", "Mar 2026"),
        ("Diplomado en Registro Sanitario LATAM (México, Brasil, Colombia, Ecuador, Chile y CAM)", "INEDUFARM", "Jun 2023"),
        ("Certificación en Armado de Dossier de Dispositivos Médicos", "Regulate", "Abr 2023"),
        ("Certificación en Trámites ante COFEPRIS", "Regulate", "Abr 2023"),
        ("Curso de Suplementos Alimenticios: requisitos regulatorios para su comercialización", "AMEPRES", "Oct 2022"),
        ("Certificación ISO 19011: Formación de Auditores Internos de Sistemas de Gestión", "Instituto Mexicano de Consultoría y Capacitación Integral", "Ago 2021"),
        ("Certificación ISO 9001:2015: Implementación de un Sistema de Gestión de Calidad", "Instituto Mexicano de Consultoría y Capacitación Integral", "Ago 2021"),
    ],
    "h_idi": "Idiomas",
    "idi": [("Español", "nativo"), ("Inglés", "C2, avanzado"), ("Alemán", "B2, intermedio · certificado Goethe-Institut")],
}

EN = {
    "lang": "en",
    "titulo": "Regulatory Affairs",
    "bajada": "B.Sc. Pharmaceutical Biotechnology Chemistry · Master’s in Quality Management · Specialisation in Sanitary Regulation (in progress)",
    "h_perfil": "Professional profile",
    "perfil": ("Regulatory Affairs specialist with 6 years of experience in the pharmaceutical and medical device industries, focused on "
               "designing and executing regulatory strategies that bring products to market in compliance with Mexican regulations. I "
               "manage the full regulatory cycle before COFEPRIS —sanitary registration and renewals, the New Molecules Committee, "
               "pharmacovigilance and technovigilance, advertising and import— for medicines (small-molecule, OTC, biologics, "
               "biotechnology, herbal and vitamin products), Class I, II and III medical devices, food supplements, herbal remedies and "
               "cosmetics. My training in quality management systems (GMP, BPD, ISO 9001, ISO 13485) and my experience as an internal "
               "auditor allow me to integrate the regulatory and quality perspectives. I have coordinated the regulatory function for a "
               "diverse portfolio and I advise commercial, distribution and marketing teams on product launches. I know the registration "
               "requirements across LATAM and work professionally in English (C2) and German (B2)."),
    "h_comp": "Core competencies",
    "comp": [
        ("Leadership and management", "regulatory strategy · coordination of multidisciplinary teams · project and timeline management · advice to commercial and marketing teams · relationship with the health authority · intercultural communication"),
        ("Regulatory", "COFEPRIS and VUCEM · sanitary registration and renewals · New Molecules Committee (CMN) · classification enquiries · prior import permits · advertising · pharmacovigilance and technovigilance · FDA (21 CFR 820) · sanitary registration in LATAM"),
        ("Quality and standards", "GMP, BPD, BPAD · ISO 9001, ISO 13485, ISO 19011 · LGS, RIS · NOM-241, NOM-240, NOM-220, NOM-137, NOM-073, NOM-072, NOM-248, NOM-251"),
        ("Products", "medicines (OTC, small-molecule, biologics, biotechnology, herbal, vitamin) · Class I, II and III medical devices · food supplements · herbal remedies · cosmetics"),
    ],
    "h_exp": "Professional experience",
    "exp": [
        {"puesto": "Regulatory Affairs Delivery Specialist", "empresa": "Freyr Life Sciences, S. de R.L. de C.V.", "fechas": "Jun 2024 – Present",
         "area": "Global regulatory consulting firm · Regulatory strategy and compliance", "puntos": [
            "I design and execute regulatory strategies for small-molecule, herbal, biologic and biotechnology medicines, including submissions to the New Molecules Committee (CMN).",
            "I manage sanitary registrations and renewals for Class I, II and III medical devices, as well as regulatory compliance for food supplements and cosmetics.",
            "I handle filings before COFEPRIS through VUCEM and follow up on pharmacovigilance and technovigilance obligations (CEMAR).",
            "I advise on advertising (LGSMP), import and export of regulated products.",
            "I support commercial, distribution and marketing teams on product launches, ensuring regulatory compliance.",
            "I conduct internal audits and help maintain the quality management system.",
        ]},
        {"puesto": "Regulatory Affairs Coordinator", "empresa": "Mino Labs, S.A. de C.V.", "fechas": "Feb 2023 – Jun 2024",
         "area": "Regulatory consulting and strategy", "puntos": [
            "Coordinated regulatory management for a diverse portfolio: medicines (small-molecule, herbal and biologics), Class I, II and III medical devices, food supplements and cosmetics.",
            "Defined the regulatory pathway for each product and handled filings before COFEPRIS, including submissions to the New Molecules Committee.",
            "Coordinated pharmacovigilance and technovigilance activities and conducted internal audits.",
            "Managed advertising compliance and import and export procedures.",
            "Advised launch, distribution and marketing teams on bringing products to market in compliance with current regulations.",
        ]},
        {"puesto": "External Regulatory Consultant, LATAM", "empresa": "Herbion International Inc. (USA)", "fechas": "Sep 2022 – Apr 2023",
         "area": "Manufacturer of food supplements and herbal remedies", "puntos": [
            "Prepared the sanitary registration dossier for herbal remedies before COFEPRIS, including the technical translation of the documentation.",
            "Reviewed qualitative-quantitative formulas and handled classification enquiries.",
            "Obtained prior import permits for products.",
            "Ensured compliance with LGS, RIS, NOM-251, NOM-248 and NOM-072.",
        ]},
        {"puesto": "Regulatory Affairs and Quality Assurance Analyst", "empresa": "Truemed, S.A. de C.V.", "fechas": "Dec 2020 – Sep 2022",
         "area": "Medical device manufacturer", "puntos": [
            "As an internal auditor, took an active part in the company’s ISO 13485 certification process with BSI Group.",
            "Managed sanitary registrations of medical devices and technovigilance before COFEPRIS, as well as FDA requirements (21 CFR 820, Quality System Regulation).",
            "Ensured compliance with NOM-241, NOM-240, NOM-073, ISO 9001, ISO 13485, ISO 19011, GMP and BPD.",
            "Followed up and closed corrective actions through root cause analysis (Ishikawa, 5 Whys); wrote standard operating procedures (SOPs) and process maps.",
            "Managed production orders, inspection of semi-finished and finished product, and batch release.",
        ]},
    ],
    "h_edu": "Education",
    "edu": [
        ("Specialisation in Sanitary Regulation of Medicines and Vaccines", "Universidad de la Salud (UNISA)", "Jan 2026 – Jan 2027 · in progress"),
        ("Master’s Degree in Quality Management", "Universidad del Valle de México", "2024"),
        ("Bachelor’s Degree in Pharmaceutical Biotechnology Chemistry (Químico Farmacéutico Biotecnólogo)", "Universidad del Valle de México", "2019"),
    ],
    "h_cert": "Diplomas and certifications",
    "cert": [
        ("Diploma in Sanitary Regulation for the Pharmaceutical Industry", "INEDUFARM", "Mar 2026"),
        ("Diploma in LATAM Sanitary Registration (Mexico, Brazil, Colombia, Ecuador, Chile and Central America)", "INEDUFARM", "Jun 2023"),
        ("Certification in Medical Device Dossier Preparation", "Regulate", "Apr 2023"),
        ("Certification in COFEPRIS Filings", "Regulate", "Apr 2023"),
        ("Course on Food Supplements: regulatory requirements for marketing", "AMEPRES", "Oct 2022"),
        ("ISO 19011 Certification: Internal Auditor Training for Management Systems", "Instituto Mexicano de Consultoría y Capacitación Integral", "Aug 2021"),
        ("ISO 9001:2015 Certification: Implementing a Quality Management System", "Instituto Mexicano de Consultoría y Capacitación Integral", "Aug 2021"),
    ],
    "h_idi": "Languages",
    "idi": [("Spanish", "native"), ("English", "C2, advanced"), ("German", "B2, intermediate · Goethe-Institut certificate")],
}
