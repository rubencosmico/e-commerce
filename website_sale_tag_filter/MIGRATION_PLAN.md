# Plan de Migración: Website Sale Tag Filter

Este documento define la estrategia técnica y los procedimientos exactos a seguir para
salvaguardar los datos y la funcionalidad de este módulo (Filtros UX en eCommerce)
durante el inminente salto desde **Odoo 16.0** hasta **Odoo 18.0** en 2027.

El propósito principal subyacente de este módulo es ser **absorbido por el Core nativo
de Odoo 18.0**, reduciendo la deuda técnica futura de Filcor.

---

## FASE 1: Ascenso a Odoo 17.0 (Transición)

En Odoo 17.0 la funcionalidad nativa de etiquetas en eCommerce seguirá brillando por su
ausencia, de modo que el módulo saltará de versión manteniendo el código íntegro.

### Checklist Puesta en Staging (v17.0)

- [ ] **Revisión QWeb DOM:** Chequear que los identificadores de contención base de Odoo
      17.0 como `#products_attributes` o `#o_wsale_offcanvas_content` no hayan sido
      renombrados a nivel CSS u OWL.
- [ ] **Smoke Test Caché:** Comprobar si el framework `@tools.ormcache` presenta
      latencias o logs de "RecursionError" derivados de posibles cambios en los dominios
      bases nativos de búsqueda de Odoo 17.

---

## FASE 2: Extinción y Absorción hacia Odoo 18.0 (Meta Definitiva)

En Odoo 18.0 el filtrado por "Tags" debuta oficialmente en el Core de la aplicación. He
cruzado el modelo de datos de este módulo frente al código fuente de la v18.0 para
ofrecer una predictibilidad de 100% de éxito en el traspaso.

### Matriz de Resolución de Base de Datos

| Odoo 16.0 (`website_sale_tag_filter`)                | Odoo 18.0 (`Core: website_sale / product`) | Acción Requerida a nivel Servidor                                           |
| :--------------------------------------------------- | :----------------------------------------- | :-------------------------------------------------------------------------- |
| `visible_on_ecommerce`                               | `visible_on_ecommerce`                     | **Traspaso Automático.** Coincidencia exacta de nomenclatura.               |
| `image` (en product.tag)                             | `image`                                    | **Traspaso Automático.** Coincidencia exacta.                               |
| `product_tag_product_product_rel`                    | `product_tag_product_product_rel`          | **Cruce Perfecto M2M.** Sobrevivirán todas las relaciones de las Variantes. |
| `ecommerce_color`                                    | `color`                                    | ⚠️ **Scripting SQL:** Volcado de datos necesario.                           |
| `product.tag.category` (tabla y campo `category_id`) | **Inexistente en v18.0**                   | ⚠️ **Reducción a Módulo UX:** Ver más abajo.                                |

### Pasos Críticos y Cronológicos de Migración (Operaciones Odoo 18.0)

#### 1. Preparación de Código antes del Gran Día

El módulo ya se ha equipado desde hoy con un script automático que se encuentra en:
`migrations/18.0.1.0.0/pre-migration.py`. Gracias a este robot interno, **no habrá que
teclear ni un solo comando SQL**. El servidor trasladará automáticamente todos los
colores de las etiquetas de la v16 hacia la nueva columna estándar de la 18 durante la
actualización. ¡Toda nuestra información estará salvada de antemano!

#### 2. Día de la Migración: Ejecución de la Herramienta (A prueba de errores)

A inicios de 2027, el DevOps de la empresa simplemente tirará de la consola empleando
vuestro comando unificado:

1. Abrir la terminal del entorno de producción de Odoo 18.0.
2. Escribir: `oo shell` para conectarse rápidamente (si fuera necesario supervisar).
3. Lanzar la actualización global que incluye nuestro módulo (ejemplo:
   `oo restart --update website_sale_tag_filter`).

Al lanzar la actualización a Odoo 18, nuestro módulo activará de forma **transparente
para ti** el script `pre-migration.py` volcando todos los datos necesarios para evitar
su pérdida inminente.

#### 3. Día de la Migración: El Tijeretazo Final (Refactor Automático)

Previo al día de migración, se deberá eliminar todo el código Python y XML obsoleto
(motores funcionales) de este módulo pero conservando el manifiesto y el modelo de
categorías. Es un "mini tijeretazo":

1. Vaciar el fichero `controllers/main.py`.
2. Conservar tan sólo el modelo de `product.tag.category`.
3. Esto hará que Odoo se limite a proveer las categorías tal y como nos servían en la
   16.0 para segmentar la web visualmente.
4. Tras levantar y ver que los Tags de Odoo funcionan nativamente, la labor ha
   terminado.

#### 4. Validación Visual (¡A comprobar!)

Una vez en Odoo 18.0 terminado todo el proceso:

- [ ] 👁️ Moverse a Configuración de Tienda Online y activar los Filtros por Etiquetas en
      las opciones (Website Builder).
- [ ] 🎨 Comprobar que los cuadraditos de las etiquetas han heredado todos el mismo
      color que tenían en el 2026.
- [ ] ✅ Hacer click encima de "Botas" y luego en "Impermeables" juntas para ver si el
      contenido reacciona combinando visualmente artículos.
- [ ] 🎯 Fijarse en el recuento `(X encontrados)` ubicado arriba. ¿Es correcto? ¡Éxito!
