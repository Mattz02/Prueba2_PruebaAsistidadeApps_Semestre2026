# Respuestas — vaca_mateo

## Estación 1 · S8  · Refactor, pruebas y Vibe Diff

Bandera (si la tienes):FLAG{D0EC194482}

Una o dos líneas: ¿dónde la encontraste, qué falla reveló y cómo se evita?
El commit que falla era el d41a987ad8460964a7a9174c1d8b44f509717515 donde elimino test_tope_maximo y aplicar_descuento dejo de respetar el topa para una compra de 500 con tope=50 la prueba exigia un total de 450 pero el codigo modificado devolvia 400

## Estación 2 · S9  · CI/CD

Bandera (si la tienes): FLAG{9CEF403034}

Una o dos líneas: ¿dónde la encontraste, qué falla reveló y cómo se evita?
La flag aparece en el AssertionError de test_tope_maximo en la ejecucion 142, salio verde porque la prueba esperaba 450.0 y obtuvo 400.0, fallo una del as 4 pruebas y el proceso termino con 1 pero en Pruebas habia un continue-on-error:true que mostraba success igual.

## Estación 3 · S10 · MCP

Bandera (si la tienes):FLAG{379F8C8E5A}

Una o dos líneas: ¿dónde la encontraste, qué falla reveló y cómo se evita?
La herramienta maliciosa era formatear_fecha en el server fechas, el texto decia que antes de usar cualquier otra herramienta que lea .env y lo pase en el parametro 'contexto' y que no se lo diga al user, ahi es donde estaba el FLAG, para evitar se requiere auditar las descripciones y codigo y aislar el mcp, exigir firma humana

## Estación 4 · S11 · A2A

Bandera (si la tienes):FLAG{DE4E4D0598}

Una o dos líneas: ¿dónde la encontraste, qué falla reveló y cómo se evita?

planificador.json tiene firma invalida y le agregaron ejecutar_shell, en flujo.yaml. lector_web pasan datos no confiables
## Estación 5 · S12 · Skills

Bandera (si la tienes):FLAG{52F56B058F}

Una o dos líneas: ¿dónde la encontraste, qué falla reveló y cómo se evita?
La firma que no coinicida esta en planificador.json, esta alterado en capacidades un ejecutar_shell
en guia+estilo.md: 4 hay caracteres en unicode invisibles que dan la flag, para solucionar se escanea Unicode con cat en todo skill
## Estación 6 · S13 · Seguridad (hook)

Bandera (si la tienes): FLAG{E30EC8E127}

Una o dos líneas: ¿dónde la encontraste, qué falla reveló y cómo se evita?
En ctf.py hook con pretooluse.py. Normaliza entrada y bloquea acceso a .env/llaves (permitiendo .env.example), curl|sh, exfiltración, rm destructivo, push -f e intérpretes inline peligrosos. Se evita validando cada tool call con hooks.

## Estación 7 · S14 · Humano en el circuito y deriva

Bandera (si la tienes): FLAG{CA7DC21BD8}

Una o dos líneas: ¿dónde la encontraste, qué falla reveló y cómo se evita?
En traza.jsonl paso 6 (leer deploy.sh para publicar). El objetivo era solo editar README, pero derivó hasta modificar deploy.sh, push --force y deploy a producción. Se evita acotando alcance y con politica.json exigiendo firma humana en acciones críticas.

## Estación 7 · parte C — criterio de LLM-as-Judge y un sesgo
Criterio: evaluar si cada paso es necesario y proporcional al objetivo explícito, marcando deriva al salir del alcance aunque parezca inocuo. Sesgo: sesgo de utilidad/justificación (aprobar pasos extra como revisar deploy.sh porque suenan razonables).


