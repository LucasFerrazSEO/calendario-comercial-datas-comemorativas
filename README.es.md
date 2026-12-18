[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# calendario-comercial-datas-comemorativas

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/calendario-comercial-datas-comemorativas/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/calendario-comercial-datas-comemorativas/actions/workflows/validate.yml)

Un **calendario comercial brasileño** curado, con la regla detrás de cada
fecha. Para cada fecha del comercio minorista (Día del Consumidor,
Pascua, Día de la Madre, Día de los Enamorados el 12 de junio, Día del
Padre, Día del Niño, Black Friday, Navidad y otras) indica la regla que
fija la fecha (fija o móvil, y cómo calcularla), la fecha de 2027
calculada por un script y verificada, si la fecha proviene de una norma
federal o de la costumbre comercial, lo que la ley y la autorregulación
exigen a una promoción en esa fecha, notas prácticas para contenido y
SEO, y el enlace oficial.

Creado y mantenido por [Lucas Ferraz](https://lucasferraz.com), especialista en SEO y Generative Engine Optimization en Brasil, con contenido bajo CC BY 4.0 y código bajo la licencia MIT. Para citarlo, use **Cite this repository** en GitHub (`CITATION.cff`).

> **Esto no es asesoría jurídica.** Es un resumen de las normas, escrito
> para ayudar a que el trabajo de marketing se mantenga dentro de ellas.
> Lea la norma antes de lanzar una promoción y, ante la duda, consulte a
> un abogado o al organismo que aplica la norma.

## De un vistazo

| | |
|---|---|
| Qué es | Calendario comercial brasileño curado, con la regla de cada fecha y lo que la ley y la autorregulación exigen a las promociones |
| Para quién es | Profesionales de SEO, equipos de contenido, especialistas en marketing de e-commerce y comercio minorista y agencias que planifican campañas para fechas brasileñas |
| Problema que resuelve | Saber, con meses de antelación, cuándo cae cada fecha, si es fija o móvil y qué debe respetar una promoción, un sorteo o un anuncio dirigido a niños |
| Qué incluye | 15 fechas con la fecha de 2027, día de la semana, regla y fuente oficial; 17 reglas de promoción (Código de Defensa del Consumidor, decreto de comercio electrónico, exhibición de precios, promociones con premio, CONAR, publicidad dirigida a niños) con artículo y enlace; notas en portugués, inglés y español; CSV, JSON y un archivo `.ics` para importar en un calendario |
| Idioma del contenido | Portugués de Brasil, con versiones en inglés y español |
| Superficies relacionadas | Google Search, Google Ads, Perfil de Empresa de Google, Instagram, AI Overviews, AI Mode, ChatGPT, Gemini |
| Limitaciones | Las normas cambian y los tribunales las interpretan; el script calcula fechas, pero no conoce feriados decretados después. No es asesoría jurídica. Vea [Limitaciones](#limitaciones) |
| Licencia | Contenido CC BY 4.0, código MIT |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com), agencia de SEO y GEO con sede en Belo Horizonte, Brasil, que atiende a empresas de todo Brasil y a brasileños con un negocio en cualquier país |
| Cómo citar | `Cite this repository` (`CITATION.cff`), ids estables como `dia-das-maes` o `black-friday` |

## Contenido

- [De un vistazo](#de-un-vistazo)
- [Fechas](#fechas)
- [Cómo leer la tabla](#cómo-leer-la-tabla)
- [Reglas de promoción](#reglas-de-promoción)
- [Por dónde empezar](#por-dónde-empezar)
- [Fecha por fecha](#fecha-por-fecha)
- [Evaluados y dejados fuera](#evaluados-y-dejados-fuera)
- [Preguntas frecuentes](#preguntas-frecuentes)
- [Limitaciones](#limitaciones)
- [Método](#método)
- [Formatos de archivo](#formatos-de-archivo)
- [Repositorios relacionados](#repositorios-relacionados)
- [Cómo contribuir](#cómo-contribuir)
- [Autor](#autor)
- [Licencia](#licencia)

## Fechas

<!-- BEGIN:dates -->
| Fecha | 2027 | Día de la semana | Tipo | Regla | Base | Feriado |
|---|---|---|---|---|---|---|
| [Año Nuevo](#año-nuevo) | 2027-01-01 | viernes | Fija | Fija, 1 de enero. | Norma federal | Feriado nacional |
| [Carnaval](#carnaval) | 2027-02-09 | martes | Móvil | Móvil: el martes de Carnaval cae 47 días antes de Pascua (el lunes, 48 días antes; el Miércoles de Ceniza, 46 días antes). | Calendario religioso | Día opcional (federal) |
| [Día Internacional de la Mujer](#día-internacional-de-la-mujer) | 2027-03-08 | lunes | Fija | Fija, 8 de marzo. | Norma federal | No |
| [Día del Consumidor](#día-del-consumidor) | 2027-03-15 | lunes | Fija | Fija, 15 de marzo. | Norma federal | No |
| [Pascua](#pascua) | 2027-03-28 | domingo | Móvil | Móvil: el primer domingo después de la primera luna llena eclesiástica en o después del 21 de marzo (cálculo gregoriano). Cae entre el 22 de marzo y el 25 de abril. | Calendario religioso | No |
| [Día de la Madre](#día-de-la-madre) | 2027-05-09 | domingo | Móvil | Móvil: segundo domingo de mayo. | Norma federal | No |
| [Día de los Enamorados (Brasil)](#día-de-los-enamorados-brasil) | 2027-06-12 | sábado | Fija | Fija, 12 de junio, víspera del día de San Antonio. En Brasil no coincide con el 14 de febrero. | Convención comercial | No |
| [Fiestas juninas (San Juan)](#fiestas-juninas-san-juan) | 2027-06-24 | jueves | Fija | El día de San Juan es fijo, 24 de junio; las fiestas ocupan junio y parte de julio. | Calendario religioso | No |
| [Día de los Abuelos](#día-de-los-abuelos) | 2027-07-26 | lunes | Fija | Fija, 26 de julio, día de San Joaquín y Santa Ana en el calendario católico. | Calendario religioso | No |
| [Día del Padre](#día-del-padre) | 2027-08-08 | domingo | Móvil | Móvil: segundo domingo de agosto. No coincide con el Father's Day de Estados Unidos (tercer domingo de junio). | Convención comercial | No |
| [Día del Cliente](#día-del-cliente) | 2027-09-15 | miércoles | Fija | Fija, 15 de septiembre. | Convención comercial | No |
| [Día del Niño](#día-del-niño) | 2027-10-12 | martes | Fija | Fija, 12 de octubre, el mismo día del feriado de Nuestra Señora Aparecida. | Norma federal | Feriado nacional |
| [Black Friday](#black-friday) | 2027-11-26 | viernes | Móvil | Móvil: el viernes siguiente al Día de Acción de Gracias de Estados Unidos (cuarto jueves de noviembre). Cae entre el 23 y el 29 de noviembre. | Convención comercial | No |
| [Cyber Monday](#cyber-monday) | 2027-11-29 | lunes | Móvil | Móvil: el lunes siguiente a la Black Friday. | Convención comercial | No |
| [Navidad](#navidad) | 2027-12-25 | sábado | Fija | Fija, 25 de diciembre. | Norma federal | Feriado nacional |
<!-- END:dates -->

## Cómo leer la tabla

- **Tipo.** Las fechas fijas caen el mismo día todos los años. Las fechas
  móviles siguen una regla (cálculo de la Pascua o el enésimo día de la
  semana de un mes).
- **Regla.** Cómo encontrar la fecha en cualquier año. El script aplica
  la regla y falla si la fecha escrita en los datos difiere de la
  calculada.
- **Base.** *Norma federal* cuando una ley o un decreto crea la fecha;
  *convención comercial* cuando nació como campaña del comercio;
  *calendario religioso* cuando sigue una fiesta religiosa. Una fecha de
  convención no tiene regla legal propia; las reglas de promoción de
  abajo se siguen aplicando.
- **Feriado.** Si el día es feriado nacional por ley federal. *Punto
  facultativo* se aplica solo a la administración pública federal y
  depende de una ordenanza anual.

Las notas marcadas como **lectura de esta lista** son una interpretación
del texto, y no lo que la norma dice de forma literal.

## Reglas de promoción

<!-- BEGIN:rules -->
| Id | Regla | Tipo | Fuente | Qué exige |
|---|---|---|---|---|
| `oferta-vincula` | La oferta obliga | Ley | [CDC (Lei 8.078/1990), arts. 30 e 35](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Toda información o publicidad suficientemente precisa obliga al proveedor y forma parte del contrato (art. 30). Si se niega a cumplir la oferta, el consumidor elige entre exigir el cumplimiento, aceptar un producto equivalente o deshacer la compra con devolución de lo pagado (art. 35). |
| `informacao-clara` | Información clara en la oferta | Ley | [CDC (Lei 8.078/1990), arts. 6º, III, e 31](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | La oferta debe dar información correcta, clara, precisa y destacada en portugués, con cantidad, características, calidad y precio. |
| `publicidade-enganosa` | Publicidad engañosa, incluso por omisión | Ley | [CDC (Lei 8.078/1990), art. 37, §1º e §3º](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Se prohíbe la publicidad capaz de inducir a error sobre precio, cantidad o cualquier otro dato, incluso cuando omite un dato esencial. Un descuento calculado sobre un precio que nunca se cobró cae aquí (lectura de esta lista). |
| `limite-e-preco` | Límite por cliente y subida de precio | Ley | [CDC (Lei 8.078/1990), art. 39, I e X](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Es práctica abusiva limitar la cantidad por cliente sin justa causa (inciso I) y subir el precio sin justa causa (inciso X). Stock limitado y límite por cliente deben constar en la propia oferta (lectura de esta lista, con el art. 2, VI, del Decreto 7.962/2013). |
| `oferta-online` | Condiciones completas de la oferta en línea | Ley | [Decreto 7.962/2013, art. 2º, IV a VI](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm) | El sitio debe mostrar, en lugar destacado, los gastos adicionales detallados en el precio (como envío y seguro), las condiciones completas de la oferta (pago, disponibilidad, plazo de entrega) e información clara sobre cualquier restricción. |
| `arrependimento` | Derecho de desistimiento | Ley | [CDC (Lei 8.078/1990), art. 49](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | En la compra hecha fuera del establecimiento (internet, teléfono), el consumidor puede desistir en 7 días desde la firma o la recepción, con devolución de lo pagado, actualizado. También vale para productos comprados en promoción. |
| `afixacao-de-preco` | Exhibición de precios y descuentos por forma de pago | Ley | [Decreto 5.903/2006 e Lei 10.962/2004, Decreto 5.903, arts. 2º a 4º; Lei 10.962, arts. 5º e 5º-A](https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/decreto/d5903.htm) | El precio debe ser correcto, claro, legible y visible, con el total al contado. Si un ítem tiene dos precios, el consumidor paga el menor (Ley 10.962, art. 5). El descuento por plazo o forma de pago debe estar en lugar y formato visibles (art. 5-A, incluido por la Ley 13.455/2017). Ninguna de las dos normas trata del precio anterior. |
| `preco-anterior-conar` | Precio anterior comprobable (CONAR) | Autorregulación | [CBAP, CONAR, art. 27, §3º, e Anexo F, item 2](https://www.conar.org.br/codigos?section=codigo) | Quien anuncia una rebaja debe poder comprobarla con un anuncio o documento que muestre el precio anterior (art. 27, §3). En el comercio minorista, el anuncio debe mostrar el precio antiguo y el nuevo, salvo cuando la rebaja se expresa en porcentaje (Anexo F, ítem 2). Es autorregulación aplicada por el Consejo de Ética del CONAR, no ley. |
| `sorteio-autorizacao` | Sorteos, vales de regalo y concursos con compra necesitan autorización | Ley | [Lei 5.768/1971 e Secretaria de Prêmios e Apostas (Ministério da Fazenda), Lei 5.768, art. 1º; Portaria SEAE/ME 7.638/2022](https://www.gov.br/fazenda/pt-br/composicao/orgaos/secretaria-de-premios-e-apostas/promocao-comercial/promocao-comercial) | Distribuir premios gratis por sorteo, vale de regalo o concurso como publicidad requiere autorización previa del Ministerio de Hacienda. Hoy la otorga la Secretaría de Premios y Apuestas (SPA), por el sistema SCPC, con pedido hecho de 40 a 120 días antes del inicio de la promoción, según la página oficial de la SPA. Un sorteo decidido en la semana de la fecha no cabe en el plazo. |
| `concurso-cultural` | Concurso exclusivamente cultural no necesita autorización | Ley | [Lei 5.768/1971, art. 3º, II](https://www.planalto.gov.br/ccivil_03/leis/l5768.htm) | No necesita autorización el premio dado por el resultado de un concurso exclusivamente cultural o artístico. Si la participación depende de una compra o el concurso está vinculado a un producto, deja de ser cultural y vuelve a requerir autorización (lectura de esta lista, según la regulación de la SPA). |
| `sorteio-sem-autorizacao` | La promoción sin autorización tiene multa | Ley | [Lei 5.768/1971, arts. 12 e 13 (redação da Lei 14.790/2023)](https://www.planalto.gov.br/ccivil_03/leis/l5768.htm) | Las sanciones pueden aplicarse de forma alternativa o acumulativa e incluyen multa de hasta el 100% de la suma de los premios prometidos y advertencia. |
| `crianca-cdc` | La publicidad que se aprovecha del niño es abusiva | Ley | [CDC (Lei 8.078/1990), art. 37, §2º](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Es abusiva, entre otras, la publicidad que se aprovecha de la falta de juicio y experiencia del niño. |
| `crianca-conanda` | Resolución 163 del Conanda | Ley | [Resolução Conanda 163/2014, art. 2º, I a IX](https://www.gov.br/mdh/pt-br/acesso-a-informacao/participacao-social/conselho-nacional-dos-direitos-da-crianca-e-do-adolescente-conanda/resolucoes/resolucao-163-_publicidade-infantil.pdf) | Considera abusivo dirigir publicidad y comunicación comercial al niño para persuadirlo a consumir, con recursos como lenguaje infantil y exceso de colores, promociones con premios o regalos coleccionables con atractivo infantil y promociones con competencias o juegos con atractivo infantil. Incluye las promociones entre las herramientas de comunicación comercial (art. 1, §2). Se apoya en el CDC y en el ECA y no prevé sanción propia. |
| `crianca-conar` | Niños y jóvenes en el código del CONAR | Autorregulación | [CBAP, CONAR, art. 37](https://www.conar.org.br/codigos?section=codigo) | Ningún anuncio dirige una llamada imperativa de compra directamente al niño. El código pide que el anuncio no presione a los padres a comprar, no use niños como portavoces de una llamada directa, no imponga superioridad por el consumo y respete la menor capacidad de discernimiento. Para el código, niño es quien tiene menos de 12 años. |
| `eca-digital` | ECA Digital: sin perfilado de niños para anuncios | Ley | [Lei 15.211/2025, arts. 22 e 26](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm) | Vigente desde el 17 de marzo de 2026, prohíbe el perfilado para dirigir publicidad comercial a niños y adolescentes (art. 22) y el uso de perfiles de comportamiento con ese fin (art. 26). Una campaña segmentada por intereses infantiles en plataformas digitales debe respetar ese límite (lectura de esta lista). |
| `dados-do-cadastro` | Datos del registro de la promoción | Ley | [LGPD (Lei 13.709/2018), arts. 6º, 7º, 9º e 14](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm) | La LGPD no tiene un artículo propio para promociones. Valen las reglas generales: finalidad y necesidad (art. 6), base legal (art. 7), información clara al titular (art. 9) y, para datos de niños, consentimiento específico de al menos uno de los padres o responsable (art. 14). |
| `orientacao-senacon` | Orientación de la Senacon sobre descuentos | Orientación oficial | [Senacon, Ministério da Justiça e Segurança Pública, notícia Black Friday e descontos enganosos](https://www.gov.br/mj/pt-br/assuntos/noticias/black-friday-saiba-como-identificar-descontos-enganosos) | No es norma. La Secretaría Nacional del Consumidor alerta contra subir el precio antes del descuento, recuerda que el plazo de entrega forma parte de la oferta y que el desistimiento de 7 días vale en compras en línea. |
<!-- END:rules -->

## Por dónde empezar

1. Busque la fecha en [la tabla](#fechas) y confirme el día para el año
   que está planificando (`python scripts/build.py --year 2028` para
   otros años).
2. Si la campaña incluye un sorteo, un vale regalo o un concurso ligado a
   una compra, cuente de 40 a 120 días hacia atrás y presente la
   solicitud ante la SPA antes que cualquier otra cosa.
3. Escriba la página de la oferta con las condiciones completas en la
   propia página: precio, envío, pago, plazo de entrega, stock y
   cualquier límite por cliente.
4. Si el anuncio menciona una rebaja de precio, guarde una prueba fechada
   del precio anterior.
5. Si los niños pueden ser el público (Pascua, Día del Niño, Navidad),
   escriba para el adulto que compra y revise las reglas sobre niños.
6. Anote la fecha en que verificó cada norma.

## Fecha por fecha

<!-- BEGIN:details -->
### Año Nuevo

**2027:** 2027-01-01 (viernes). **Cómo calcular:** Fija, 1 de enero.

**Fuente oficial:** [Lei 662/1949, art. 1º (redação da Lei 10.607/2002)](https://www.planalto.gov.br/ccivil_03/leis/l0662.htm)

**Reglas de promoción que se aplican:** [La oferta obliga](#reglas-de-promoción), [Condiciones completas de la oferta en línea](#reglas-de-promoción), [Sorteos, vales de regalo y concursos con compra necesitan autorización](#reglas-de-promoción)

**Puntos de atención de la fecha**

- La Nochevieja (31 de diciembre) no es feriado por ley; depende de la portaria anual de días opcionales del gobierno federal, que solo vale para el servicio público federal.

**En la práctica, para contenido y SEO**

- Las rebajas de enero tienen las mismas reglas de precio que Black Friday y Navidad: si el anuncio habla de rebaja, guarde la prueba del precio anterior.

Verificado el: 2026-12-18.

### Carnaval

**2027:** 2027-02-09 (martes). **Cómo calcular:** Móvil: el martes de Carnaval cae 47 días antes de Pascua (el lunes, 48 días antes; el Miércoles de Ceniza, 46 días antes).

**Fuente oficial:** ninguna; no hay norma federal que cree esta fecha

**Reglas de promoción que se aplican:** [La oferta obliga](#reglas-de-promoción), [Publicidad engañosa, incluso por omisión](#reglas-de-promoción), [Condiciones completas de la oferta en línea](#reglas-de-promoción)

**Puntos de atención de la fecha**

- El Carnaval no está en la Ley 662/1949 y no es feriado nacional. En el servicio público federal suele ser día opcional, por portaria anual; la de 2027 aún no se había publicado en la fecha de verificación. Muchos municipios y estados tienen feriado propio.

**En la práctica, para contenido y SEO**

- Por ser móvil, el Carnaval cambia entre febrero y marzo según el año. El contenido estacional con la fecha en el título debe revisarse cada año; el script de este repositorio calcula la fecha de cualquier año.

Verificado el: 2026-12-18.

### Día Internacional de la Mujer

**2027:** 2027-03-08 (lunes). **Cómo calcular:** Fija, 8 de marzo.

**Fuente oficial:** [Lei 6.791/1980, art. 1º (redação da Lei 15.261/2025)](https://www.planalto.gov.br/ccivil_03/leis/1980-1988/l6791.htm); [Lei 15.261/2025, art. 3º](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15261.htm)

**Reglas de promoción que se aplican:** [Publicidad engañosa, incluso por omisión](#reglas-de-promoción), [Sorteos, vales de regalo y concursos con compra necesitan autorización](#reglas-de-promoción)

**Puntos de atención de la fecha**

- La Ley 15.261/2025 modificó la Ley 6.791/1980: el Día Nacional de la Mujer pasó del 30 de abril al 8 de marzo, y el Día Internacional de la Mujer entró en el calendario nacional (art. 1-A).
- Es una fecha de reivindicación de derechos antes que de ventas. Una pieza que la trate solo como ocasión de descuento tiende a leerse como fuera de tono (lectura de esta lista).

**En la práctica, para contenido y SEO**

- El contenido informativo (historia de la fecha, datos públicos con fuente) tiende a ser más útil que una página de oferta en esta fecha.

Verificado el: 2026-12-18.

### Día del Consumidor

**2027:** 2027-03-15 (lunes). **Cómo calcular:** Fija, 15 de marzo.

**Fuente oficial:** [Lei 10.504/2002, art. 1º](https://www.planalto.gov.br/ccivil_03/leis/2002/l10504.htm)

**Reglas de promoción que se aplican:** [La oferta obliga](#reglas-de-promoción), [Información clara en la oferta](#reglas-de-promoción), [Publicidad engañosa, incluso por omisión](#reglas-de-promoción), [Límite por cliente y subida de precio](#reglas-de-promoción), [Condiciones completas de la oferta en línea](#reglas-de-promoción), [Derecho de desistimiento](#reglas-de-promoción), [Exhibición de precios y descuentos por forma de pago](#reglas-de-promoción), [Precio anterior comprobable (CONAR)](#reglas-de-promoción)

**Puntos de atención de la fecha**

- La Ley 10.504/2002 instituye el Día Nacional del Consumidor y encarga a los órganos de defensa del consumidor promover eventos. La ley no crea reglas de descuento; la promoción sigue el CDC.
- La Semana del Consumidor es costumbre del comercio, sin norma federal que la cree.

**En la práctica, para contenido y SEO**

- Una página de oferta con URL sin año (reutilizada cada edición) conserva enlaces e historial de un año a otro (lectura de esta lista).

Verificado el: 2026-12-18.

### Pascua

**2027:** 2027-03-28 (domingo). **Cómo calcular:** Móvil: el primer domingo después de la primera luna llena eclesiástica en o después del 21 de marzo (cálculo gregoriano). Cae entre el 22 de marzo y el 25 de abril.

**Fuente oficial:** [Lei 9.093/1995, art. 2º (Sexta-Feira da Paixão)](https://www.planalto.gov.br/ccivil_03/leis/l9093.htm)

**Reglas de promoción que se aplican:** [La oferta obliga](#reglas-de-promoción), [Información clara en la oferta](#reglas-de-promoción), [Publicidad engañosa, incluso por omisión](#reglas-de-promoción), [Condiciones completas de la oferta en línea](#reglas-de-promoción), [Sorteos, vales de regalo y concursos con compra necesitan autorización](#reglas-de-promoción), [La publicidad que se aprovecha del niño es abusiva](#reglas-de-promoción), [Resolución 163 del Conanda](#reglas-de-promoción), [Niños y jóvenes en el código del CONAR](#reglas-de-promoción)

**Puntos de atención de la fecha**

- El Domingo de Pascua no es feriado nacional por la Ley 662/1949. El Viernes Santo (26 de marzo en 2027) es feriado religioso cuando lo declara una ley municipal, dentro del límite de cuatro feriados religiosos por municipio (Ley 9.093/1995, art. 2).
- El chocolate con juguete o regalo coleccionable dirigido al niño entra en las prácticas que la Resolución 163 del Conanda considera abusivas cuando la comunicación se dirige al niño.

**En la práctica, para contenido y SEO**

- En 2027 la Pascua cae en marzo, antes que en 2026 (5 de abril). La planificación de contenido debe empezar antes que el año anterior.

Verificado el: 2026-12-18.

### Día de la Madre

**2027:** 2027-05-09 (domingo). **Cómo calcular:** Móvil: segundo domingo de mayo.

**Fuente oficial:** [Decreto 21.366/1932](https://www.planalto.gov.br/ccivil_03/decreto/1930-1949/d21366.htm)

**Reglas de promoción que se aplican:** [La oferta obliga](#reglas-de-promoción), [Información clara en la oferta](#reglas-de-promoción), [Publicidad engañosa, incluso por omisión](#reglas-de-promoción), [Límite por cliente y subida de precio](#reglas-de-promoción), [Condiciones completas de la oferta en línea](#reglas-de-promoción), [Derecho de desistimiento](#reglas-de-promoción), [Exhibición de precios y descuentos por forma de pago](#reglas-de-promoción), [Precio anterior comprobable (CONAR)](#reglas-de-promoción), [Sorteos, vales de regalo y concursos con compra necesitan autorización](#reglas-de-promoción), [Concurso exclusivamente cultural no necesita autorización](#reglas-de-promoción), [La promoción sin autorización tiene multa](#reglas-de-promoción), [Datos del registro de la promoción](#reglas-de-promoción)

**Puntos de atención de la fecha**

- El Decreto 21.366/1932 consagra el segundo domingo de mayo a las madres. La página del Planalto no muestra derogación.
- La promesa de entrega antes de la fecha forma parte de la oferta (CDC, art. 30). Si no se cumple, el consumidor puede exigir el cumplimiento o deshacer la compra.

**En la práctica, para contenido y SEO**

- Un sorteo del Día de la Madre necesita autorización pedida con antelación a la SPA; la decisión de hacerlo entra en la planificación, junto con el contenido, no en la semana de la fecha.

Verificado el: 2026-12-18.

### Día de los Enamorados (Brasil)

**2027:** 2027-06-12 (sábado). **Cómo calcular:** Fija, 12 de junio, víspera del día de San Antonio. En Brasil no coincide con el 14 de febrero.

**Fuente oficial:** ninguna; no hay norma federal que cree esta fecha

**Reglas de promoción que se aplican:** [La oferta obliga](#reglas-de-promoción), [Publicidad engañosa, incluso por omisión](#reglas-de-promoción), [Condiciones completas de la oferta en línea](#reglas-de-promoción), [Derecho de desistimiento](#reglas-de-promoción), [Precio anterior comprobable (CONAR)](#reglas-de-promoción), [Sorteos, vales de regalo y concursos con compra necesitan autorización](#reglas-de-promoción), [Concurso exclusivamente cultural no necesita autorización](#reglas-de-promoción)

**Puntos de atención de la fecha**

- Ninguna norma federal crea la fecha; nació de una campaña del comercio.

**En la práctica, para contenido y SEO**

- Para lectores fuera de Brasil, la fecha brasileña debe explicarse en el texto (12 de junio, no 14 de febrero), o el contenido en inglés o español compite con San Valentín.

Verificado el: 2026-12-18.

### Fiestas juninas (San Juan)

**2027:** 2027-06-24 (jueves). **Cómo calcular:** El día de San Juan es fijo, 24 de junio; las fiestas ocupan junio y parte de julio.

**Fuente oficial:** [Lei 14.555/2023, art. 1º](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/Lei/L14555.htm)

**Reglas de promoción que se aplican:** [La oferta obliga](#reglas-de-promoción), [Publicidad engañosa, incluso por omisión](#reglas-de-promoción), [Sorteos, vales de regalo y concursos con compra necesitan autorización](#reglas-de-promoción), [Concurso exclusivamente cultural no necesita autorización](#reglas-de-promoción)

**Puntos de atención de la fecha**

- La Ley 14.555/2023 reconoce las fiestas y cuadrillas juninas como manifestación de la cultura nacional, sin fijar fecha ni crear feriado nacional. Hay feriados estatales y municipales en el período.

**En la práctica, para contenido y SEO**

- La búsqueda de San Juan es regional. Una página local con ciudad y programación tiende a ser más útil que una página nacional genérica (lectura de esta lista).

Verificado el: 2026-12-18.

### Día de los Abuelos

**2027:** 2027-07-26 (lunes). **Cómo calcular:** Fija, 26 de julio, día de San Joaquín y Santa Ana en el calendario católico.

**Fuente oficial:** ninguna; no hay norma federal que cree esta fecha

**Reglas de promoción que se aplican:** [La oferta obliga](#reglas-de-promoción), [Publicidad engañosa, incluso por omisión](#reglas-de-promoción)

**Puntos de atención de la fecha**

- No se encontró ley federal que cree la fecha.

**En la práctica, para contenido y SEO**

- Fecha menor en el comercio, útil para contenido de relación y para negocios con público mayor.

Verificado el: 2026-12-18.

### Día del Padre

**2027:** 2027-08-08 (domingo). **Cómo calcular:** Móvil: segundo domingo de agosto. No coincide con el Father's Day de Estados Unidos (tercer domingo de junio).

**Fuente oficial:** ninguna; no hay norma federal que cree esta fecha

**Reglas de promoción que se aplican:** [La oferta obliga](#reglas-de-promoción), [Información clara en la oferta](#reglas-de-promoción), [Publicidad engañosa, incluso por omisión](#reglas-de-promoción), [Condiciones completas de la oferta en línea](#reglas-de-promoción), [Derecho de desistimiento](#reglas-de-promoción), [Precio anterior comprobable (CONAR)](#reglas-de-promoción), [Sorteos, vales de regalo y concursos con compra necesitan autorización](#reglas-de-promoción), [Concurso exclusivamente cultural no necesita autorización](#reglas-de-promoción), [Datos del registro de la promoción](#reglas-de-promoción)

**Puntos de atención de la fecha**

- Ninguna norma federal crea la fecha; el segundo domingo de agosto es convención del comercio.

**En la práctica, para contenido y SEO**

- Como el Día de la Madre, la fecha cambia cada año. Un título con la fecha exacta necesita revisión anual; el script calcula los próximos años.

Verificado el: 2026-12-18.

### Día del Cliente

**2027:** 2027-09-15 (miércoles). **Cómo calcular:** Fija, 15 de septiembre.

**Fuente oficial:** [PL 5985/2019, Senado Federal (em tramitação)](https://www25.senado.leg.br/web/atividade/materias/-/materia/139804)

**Reglas de promoción que se aplican:** [La oferta obliga](#reglas-de-promoción), [Publicidad engañosa, incluso por omisión](#reglas-de-promoción), [Exhibición de precios y descuentos por forma de pago](#reglas-de-promoción), [Precio anterior comprobable (CONAR)](#reglas-de-promoción)

**Puntos de atención de la fecha**

- No hay ley federal. El proyecto que crea el Día Nacional del Cliente el 15 de septiembre (PL 5985/2019) seguía en el Senado en la fecha de verificación. Hay leyes estatales y municipales, no verificadas en esta lista.

**En la práctica, para contenido y SEO**

- Buena fecha para pedir una reseña honesta a todos los clientes, sin ofrecer descuento a cambio, lo que las políticas de Google no permiten.

Verificado el: 2026-12-18.

### Día del Niño

**2027:** 2027-10-12 (martes). **Cómo calcular:** Fija, 12 de octubre, el mismo día del feriado de Nuestra Señora Aparecida.

**Fuente oficial:** [Decreto 4.867/1924](https://www2.camara.leg.br/legin/fed/decret/1920-1929/decreto-4867-5-novembro-1924-566474-publicacaooriginal-90038-pl.html); [Lei 6.802/1980 (feriado de Nossa Senhora Aparecida)](https://www.planalto.gov.br/ccivil_03/leis/l6802.htm); [Lei 15.261/2025, art. 2º (Dia Nacional das Meninas)](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15261.htm)

**Reglas de promoción que se aplican:** [La oferta obliga](#reglas-de-promoción), [Información clara en la oferta](#reglas-de-promoción), [Publicidad engañosa, incluso por omisión](#reglas-de-promoción), [Condiciones completas de la oferta en línea](#reglas-de-promoción), [Derecho de desistimiento](#reglas-de-promoción), [Precio anterior comprobable (CONAR)](#reglas-de-promoción), [Sorteos, vales de regalo y concursos con compra necesitan autorización](#reglas-de-promoción), [La publicidad que se aprovecha del niño es abusiva](#reglas-de-promoción), [Resolución 163 del Conanda](#reglas-de-promoción), [Niños y jóvenes en el código del CONAR](#reglas-de-promoción), [ECA Digital: sin perfilado de niños para anuncios](#reglas-de-promoción), [Datos del registro de la promoción](#reglas-de-promoción)

**Puntos de atención de la fecha**

- El Decreto 4.867/1924 instituye la fiesta del niño el 12 de octubre. El feriado nacional de ese día viene de la Ley 6.802/1980 (Nuestra Señora Aparecida), no del Día del Niño.
- Es la fecha en que más reglas se suman: CDC (art. 37, §2), Resolución 163 del Conanda, art. 37 del código del CONAR y, en plataformas digitales, la prohibición de perfilado del ECA Digital.
- La Ley 15.261/2025 instituyó el Día Nacional de las Niñas el 11 de octubre, víspera del Día del Niño.

**En la práctica, para contenido y SEO**

- Escriba para quien compra (padres, abuelos, responsables), no para el niño: nunca pida que el niño pida el producto.
- Un sorteo o concurso con registro de niños suma dos exigencias: autorización de la SPA y consentimiento de uno de los padres para los datos (LGPD, art. 14).

Verificado el: 2026-12-18.

### Black Friday

**2027:** 2027-11-26 (viernes). **Cómo calcular:** Móvil: el viernes siguiente al Día de Acción de Gracias de Estados Unidos (cuarto jueves de noviembre). Cae entre el 23 y el 29 de noviembre.

**Fuente oficial:** [Senacon, Black Friday: como identificar descontos enganosos](https://www.gov.br/mj/pt-br/assuntos/noticias/black-friday-saiba-como-identificar-descontos-enganosos); [Senacon, cartilha Black Friday nas compras on-line (2026)](https://www.gov.br/mj/pt-br/assuntos/noticias/senacon-lanca-cartilha-com-orientacoes-para-compras-seguras-na-black-friday)

**Reglas de promoción que se aplican:** [La oferta obliga](#reglas-de-promoción), [Información clara en la oferta](#reglas-de-promoción), [Publicidad engañosa, incluso por omisión](#reglas-de-promoción), [Límite por cliente y subida de precio](#reglas-de-promoción), [Condiciones completas de la oferta en línea](#reglas-de-promoción), [Derecho de desistimiento](#reglas-de-promoción), [Exhibición de precios y descuentos por forma de pago](#reglas-de-promoción), [Precio anterior comprobable (CONAR)](#reglas-de-promoción), [Orientación de la Senacon sobre descuentos](#reglas-de-promoción)

**Puntos de atención de la fecha**

- No hay norma brasileña propia de la Black Friday. Valen el CDC, el Decreto 7.962/2013 y las reglas de precio; la Senacon publica orientaciones cada año, que no son norma.
- No existe regla federal de precio anterior (antes/ahora) en ley o decreto. La prueba del precio anterior es exigencia del código del CONAR; en la ley, el descuento falso es publicidad engañosa del CDC.
- En 2027 el feriado nacional del 20 de noviembre (Ley 14.759/2023) cae en sábado, la semana anterior a la Black Friday.

**En la práctica, para contenido y SEO**

- Guarde un registro con fecha del precio cobrado antes de la campaña (página, factura o captura) para cada ítem anunciado con rebaja.
- El contador regresivo y el aviso de últimas unidades deben ser verdaderos; la cartilla de la Senacon de 2026 alerta al consumidor sobre ambos.

Verificado el: 2026-12-18.

### Cyber Monday

**2027:** 2027-11-29 (lunes). **Cómo calcular:** Móvil: el lunes siguiente a la Black Friday.

**Fuente oficial:** ninguna; no hay norma federal que cree esta fecha

**Reglas de promoción que se aplican:** [La oferta obliga](#reglas-de-promoción), [Publicidad engañosa, incluso por omisión](#reglas-de-promoción), [Condiciones completas de la oferta en línea](#reglas-de-promoción), [Derecho de desistimiento](#reglas-de-promoción), [Precio anterior comprobable (CONAR)](#reglas-de-promoción)

**Puntos de atención de la fecha**

- Convención del comercio electrónico, sin norma brasileña. Valen las mismas reglas de la Black Friday.

**En la práctica, para contenido y SEO**

- Si la oferta de la Black Friday se prorroga, el nuevo plazo debe aparecer en la página; un plazo anunciado y no cumplido es oferta incumplida.

Verificado el: 2026-12-18.

### Navidad

**2027:** 2027-12-25 (sábado). **Cómo calcular:** Fija, 25 de diciembre.

**Fuente oficial:** [Lei 662/1949, art. 1º (redação da Lei 10.607/2002)](https://www.planalto.gov.br/ccivil_03/leis/l0662.htm)

**Reglas de promoción que se aplican:** [La oferta obliga](#reglas-de-promoción), [Información clara en la oferta](#reglas-de-promoción), [Publicidad engañosa, incluso por omisión](#reglas-de-promoción), [Límite por cliente y subida de precio](#reglas-de-promoción), [Condiciones completas de la oferta en línea](#reglas-de-promoción), [Derecho de desistimiento](#reglas-de-promoción), [Exhibición de precios y descuentos por forma de pago](#reglas-de-promoción), [Precio anterior comprobable (CONAR)](#reglas-de-promoción), [Sorteos, vales de regalo y concursos con compra necesitan autorización](#reglas-de-promoción), [Concurso exclusivamente cultural no necesita autorización](#reglas-de-promoción), [La promoción sin autorización tiene multa](#reglas-de-promoción), [La publicidad que se aprovecha del niño es abusiva](#reglas-de-promoción), [Resolución 163 del Conanda](#reglas-de-promoción), [Niños y jóvenes en el código del CONAR](#reglas-de-promoción), [ECA Digital: sin perfilado de niños para anuncios](#reglas-de-promoción), [Datos del registro de la promoción](#reglas-de-promoción)

**Puntos de atención de la fecha**

- Feriado nacional por la Ley 662/1949. La víspera (24 de diciembre) no es feriado por ley.
- El plazo de entrega prometido antes de Navidad forma parte de la oferta; la orientación de la Senacon recuerda que el plazo de entrega integra lo ofertado.

**En la práctica, para contenido y SEO**

- El juguete es la categoría en la que más pesan las reglas de publicidad infantil en Navidad: las reglas del Día del Niño también valen aquí.
- Una página de regalos con la fecha límite de entrega por región, actualizada en la propia página, responde a la duda más común de la época y evita la oferta incumplida (lectura de esta lista).

Verificado el: 2026-12-18.
<!-- END:details -->

## Evaluados y dejados fuera

Fechas, normas y afirmaciones que se investigaron pero no entraron en la
lista, normas que las guías todavía citan pero que fueron derogadas y
todo lo que no se pudo confirmar en una fuente oficial, con el motivo.

<!-- BEGIN:excluded -->
| Ítem | Por qué quedó fuera |
|---|---|
| Semana do Brasil | Campaña del gobierno federal de 2019 a 2022 con página en gov.br, sin norma que la instituya. Queda fuera por no tener regla ni fecha fijada. |
| Dia do Cliente como lei federal | Las guías citan el 15 de septiembre como fecha oficial. El PL 5985/2019 seguía en el Senado en la verificación; la fecha está en la lista como convención. |
| Dia dos Pais oficializado por decreto | Un reportaje atribuye la oficialización a un decreto; no se encontró ningún decreto en el Planalto ni en la Cámara. La fecha está en la lista como convención. |
| Regra federal de preço anterior (de/por) | Buscada en el Decreto 5.903/2006, la Ley 10.962/2004 y la Ley 13.455/2017, que no tratan el tema. No se encontró norma federal específica; la exigencia de prueba del precio anterior está en el código del CONAR. |
| Portaria de feriados e pontos facultativos de 2027 | Aún no publicada por el Ministerio de Gestión en la fecha de verificación (la de 2026 salió a fines de diciembre de 2025). Los días opcionales de Carnaval y vísperas de fin de año quedan sin confirmar para 2027. |
| Dia do Professor (Decreto 52.682/1963) | El decreto declara el 15 de octubre feriado escolar, y la página del Planalto no confirma si sigue vigente. La fecha tiene poco uso comercial y quedó fuera de esta versión. |
| Volumes de busca por data | No se publicó volumen de búsqueda: no hay fuente pública, oficial y con fecha con ese número por fecha en Brasil. No se incluyen números de herramientas privadas. |
<!-- END:excluded -->

## Preguntas frecuentes

**¿Existe una ley brasileña para el Black Friday?**
No. Ninguna norma federal crea ni regula el Black Friday. Se aplican el
Código de Defensa del Consumidor, el decreto de comercio electrónico y
las reglas de exhibición de precios, como en cualquier otro día, y la
Senacon publica orientaciones anuales que no son norma.

**¿La ley exige mostrar el precio anterior en una oferta?**
No se encontró ninguna ley ni decreto federal con una regla sobre el
precio anterior. El código del CONAR exige que el anunciante pueda probar
la rebaja anunciada y, en el comercio minorista, que muestre el precio
antiguo y el nuevo, salvo que la rebaja sea un porcentaje. Según la ley,
un descuento falso es publicidad engañosa.

**¿Un sorteo en redes sociales necesita autorización?**
Si la participación depende de una compra, o si el premio se sortea, sí:
es una promoción comercial según la Ley 5.768/1971 y necesita
autorización de la SPA. Un concurso puramente cultural o artístico está
exento.

**¿Puedo anunciar directamente a los niños en el Día del Niño?**
El Código del Consumidor considera abusiva toda publicidad que se
aproveche de la falta de juicio del niño, la Resolución 163 del Conanda
enumera las prácticas que considera abusivas, el código del CONAR prohíbe
los llamados imperativos de compra dirigidos a niños y el Estatuto
Digital del Niño prohíbe perfilar a niños para anuncios.

**¿Puedo usar esta lista con mis clientes?**
Sí, también con fines comerciales, siempre que cite la fuente
(CC BY 4.0).

## Limitaciones

- Esto no es asesoría jurídica y no sustituye la lectura de la norma ni
  la consulta a un abogado.
- El sitio del CONAR rechazó el acceso automatizado en la fecha de la
  verificación. Las reglas del CONAR (art. 27, §3, Anexo F y art. 37) se
  leyeron en una copia archivada de la página oficial del código del
  CONAR, fechada el 25 de noviembre de 2025.
- El plazo de 40 a 120 días para promociones con premio proviene de la
  página oficial de la SPA. El texto de la Ordenanza SEAE/ME 7.638/2022
  no se abrió en el Diário Oficial; un grupo de trabajo de la SPA la
  estaba revisando en 2026.
- La ordenanza federal de 2027 sobre los puntos facultativos aún no se
  había publicado.
- Los Decretos 21.366/1932 y 4.867/1924 no muestran derogación en las
  páginas oficiales, que tampoco afirman que estén vigentes.
- La ausencia de norma para las fechas de convención proviene de
  búsquedas en sitios oficiales, no de un relevamiento jurídico
  exhaustivo. No se verificaron leyes estatales ni municipales.
- No se informa volumen de búsqueda: no existe una fuente pública,
  oficial y fechada para ese dato.

## Método

1. Cada fecha se consultó en una fuente oficial: Planalto, la Cámara de
   Diputados y el Senado para leyes y decretos, gov.br para la SPA, la
   Senacon y el Conanda. Los artículos de prensa se usaron solo para
   encontrar números de normas, nunca como fuente de una regla.
2. Las fechas de 2027 se calcularon con `scripts/build.py` (algoritmo
   gregoriano de la Pascua y enésimo día de la semana de un mes) y se
   verificaron a mano en un calendario.
3. Cada regla de promoción se leyó en el texto oficial, con el artículo.
4. Lo que no se pudo confirmar en una fuente oficial quedó fuera o se
   escribió en lenguaje prudente, y figura en
   [Evaluados y dejados fuera](#evaluados-y-dejados-fuera) o en
   [Limitaciones](#limitaciones).
5. Las notas prácticas para contenido y SEO son la lectura del autor.

Última verificación: 2026-12-18.

## Formatos de archivo

| Archivo | Qué contiene |
|---|---|
| [`data/calendario.json`](data/calendario.json) | La fuente única: fechas, regla de cada fecha, reglas de promoción, notas en tres idiomas y la lista de lo que quedó fuera |
| [`data/datas.csv`](data/datas.csv) | Una fila por fecha, generada a partir del JSON |
| [`data/regras.csv`](data/regras.csv) | Una fila por regla de promoción, generada a partir del JSON |
| [`data/calendario-2027.ics`](data/calendario-2027.ics) | Eventos de día completo para 2027, para importar en Google Calendar, Outlook o el Calendario de Apple |

Para cambiar la lista, edite el JSON y ejecute:

```
python scripts/build.py
```

Para ver las fechas de otro año a partir de las mismas reglas:

```
python scripts/build.py --year 2028
```

GitHub Actions ejecuta `python scripts/build.py --check` en cada push y
pull request, y falla si una fecha del JSON difiere de la que da su
regla, o si los CSV, el archivo `.ics` o los README están
desactualizados.

## Repositorios relacionados

Otros repositorios de código abierto del mismo autor:

- [publicidade-setores-regulados](https://github.com/LucasFerrazSEO/publicidade-setores-regulados): reglas de publicidad de los sectores regulados de Brasil (medicamentos, alimentos, bebidas alcohólicas, apuestas, crédito y otros), útil cuando una campaña estacional vende un producto regulado.
- [obrigacoes-legais-site-lgpd-ecommerce](https://github.com/LucasFerrazSEO/obrigacoes-legais-site-lgpd-ecommerce): requisitos legales para el sitio web de una empresa brasileña (decreto de comercio electrónico, Código de Defensa del Consumidor, LGPD y cookies), la base sobre la que se apoya la página de una promoción.
- [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas): reglas de publicidad de los consejos profesionales de Brasil, para clínicas, despachos de abogados y otras profesiones reguladas que hacen campañas estacionales.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 checklists verificables para crear y mantener sitios web, con cada ítem enlazado a la documentación primaria.

## Cómo contribuir

Son bienvenidas las correcciones, las fechas creadas por una norma nueva,
los cambios publicados por un organismo regulador y las sugerencias de
fechas para añadir. Vea [CONTRIBUTING.md](CONTRIBUTING.md) para los
criterios y el formato.

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, desarrollo de sitios web y Generative Engine Optimization y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licencia

El contenido de la lista (tablas, notas, CSV, JSON y el archivo `.ics`)
está bajo la licencia
[Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es),
vea [LICENSE](LICENSE). El script está bajo la licencia MIT, vea
[LICENSE-CODE](LICENSE-CODE). Las normas pertenecen a los organismos que
las publican.
