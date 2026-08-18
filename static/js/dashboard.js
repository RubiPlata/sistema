async function cargarDatos(url) {
    const respuesta = await fetch(url);
    return await respuesta.json();
}

function dibujarBarras(contenedorId, datos, campoEtiqueta, campoValor) {
    const contenedor = document.getElementById(contenedorId);
    if (!datos.length) {
        contenedor.innerHTML = "<p>Sin datos disponibles</p>";
        return;
    }
    const maximo = Math.max(...datos.map(d => Number(d[campoValor]) || 0));
    let html = "";
    datos.forEach(d => {
        const valor = Number(d[campoValor]) || 0;
        const porcentaje = maximo ? (valor / maximo) * 100 : 0;
        html += `
            <div class="fila-barra">
                <span class="etiqueta-barra">${d[campoEtiqueta] ?? "N/A"}</span>
                <div class="barra-fondo"><div class="barra" style="width:${porcentaje}%"></div></div>
                <span class="valor-barra">${valor.toFixed ? valor.toFixed(1) : valor}</span>
            </div>`;
    });
    contenedor.innerHTML = html;
}

function dibujarTabla(contenedorId, datos, columnas) {
    const contenedor = document.getElementById(contenedorId);
    if (!datos.length) {
        contenedor.innerHTML = "<p>Sin datos disponibles</p>";
        return;
    }
    let html = "<table class='tabla'><thead><tr>";
    columnas.forEach(c => html += `<th>${c.label}</th>`);
    html += "</tr></thead><tbody>";
    datos.forEach(fila => {
        html += "<tr>";
        columnas.forEach(c => html += `<td>${fila[c.campo] ?? ""}</td>`);
        html += "</tr>";
    });
    html += "</tbody></table>";
    contenedor.innerHTML = html;
}

document.addEventListener("DOMContentLoaded", async () => {
    const linea = await cargarDatos("/reportes/api/linea-mas-eficiente");
    dibujarBarras("grafico-linea", linea, "_id", "total_producido");

    const fallas = await cargarDatos("/reportes/api/maquinas-mas-fallas");
    dibujarBarras("grafico-fallas", fallas, "_id", "total_fallas");

    const defectos = await cargarDatos("/reportes/api/productos-mas-defectos");
    dibujarBarras("grafico-defectos", defectos, "_id", "total_defectos");

    const operadores = await cargarDatos("/reportes/api/operadores-mas-productivos");
    dibujarBarras("grafico-operadores", operadores, "_id", "total_producido");

    const causas = await cargarDatos("/reportes/api/causas-paro");
    dibujarBarras("grafico-paros", causas, "_id", "total_minutos");

    const prediccion = await cargarDatos("/reportes/api/prediccion-fallas");
    dibujarTabla("tabla-prediccion", prediccion, [
        { campo: "maquina", label: "Máquina" },
        { campo: "codigo", label: "Código" },
        { campo: "riesgo", label: "Riesgo" },
        { campo: "recomendacion", label: "Recomendación" },
    ]);

    const clustering = await cargarDatos("/reportes/api/clustering-maquinas");
    dibujarTabla("tabla-clustering", clustering, [
        { campo: "maquina", label: "Máquina" },
        { campo: "codigo", label: "Código" },
        { campo: "grupo", label: "Grupo" },
        { campo: "num_fallas", label: "Fallas" },
        { campo: "num_paros", label: "Paros" },
        { campo: "minutos_paro", label: "Min. Paro" },
        { campo: "produccion_total", label: "Producción" },
    ]);

    const correlacion = await cargarDatos("/reportes/api/variables-influyen-defectos");
    if (correlacion.correlaciones && correlacion.correlaciones.length) {
        dibujarTabla("tabla-correlacion", correlacion.correlaciones, [
            { campo: "variable", label: "Variable" },
            { campo: "correlacion", label: "Correlación" },
            { campo: "interpretacion", label: "Interpretación" },
        ]);
    } else {
        document.getElementById("tabla-correlacion").innerHTML =
            `<p>${correlacion.mensaje || "Sin datos suficientes."}</p>`;
    }

    const acciones = await cargarDatos("/reportes/api/acciones-tiempos-muertos");
    dibujarTabla("tabla-acciones", acciones, [
        { campo: "causa", label: "Causa de paro" },
        { campo: "minutos_totales", label: "Min. totales" },
        { campo: "eventos", label: "Eventos" },
        { campo: "accion_recomendada", label: "Acción recomendada" },
    ]);
});
async function cargarDatos(url) {
    const respuesta = await fetch(url);
    return await respuesta.json();
}

function dibujarTabla(contenedorId, datos, columnas) {
    const contenedor = document.getElementById(contenedorId);
    if (!datos || !datos.length) {
        contenedor.innerHTML = "<p>Sin datos disponibles</p>";
        return;
    }
    let html = "<table class='tabla'><thead><tr>";
    columnas.forEach(c => html += `<th>${c.label}</th>`);
    html += "</tr></thead><tbody>";
    datos.forEach(fila => {
        html += "<tr>";
        columnas.forEach(c => html += `<td>${fila[c.campo] ?? ""}</td>`);
        html += "</tr>";
    });
    html += "</tbody></table>";
    contenedor.innerHTML = html;
}

document.addEventListener("DOMContentLoaded", async () => {
    try {
        const prediccion = await cargarDatos("/reportes/api/prediccion-fallas");
        dibujarTabla("tabla-prediccion", prediccion, [
            { campo: "maquina", label: "Máquina" },
            { campo: "codigo", label: "Código" },
            { campo: "riesgo", label: "Riesgo" },
            { campo: "recomendacion", label: "Recomendación" },
        ]);
    } catch (e) { console.error("Error cargando predicción:", e); }

    try {
        const clustering = await cargarDatos("/reportes/api/clustering-maquinas");
        dibujarTabla("tabla-clustering", clustering, [
            { campo: "maquina", label: "Máquina" },
            { campo: "codigo", label: "Código" },
            { campo: "grupo", label: "Grupo" },
            { campo: "num_fallas", label: "Fallas" },
            { campo: "num_paros", label: "Paros" },
            { campo: "minutos_paro", label: "Min. Paro" },
            { campo: "produccion_total", label: "Producción" },
        ]);
    } catch (e) { console.error("Error cargando clustering:", e); }

    try {
        const acciones = await cargarDatos("/reportes/api/acciones-tiempos-muertos");
        dibujarTabla("tabla-acciones", acciones, [
            { campo: "causa", label: "Causa de paro" },
            { campo: "minutos_totales", label: "Min. totales" },
            { campo: "eventos", label: "Eventos" },
            { campo: "accion_recomendada", label: "Acción recomendada" },
        ]);
    } catch (e) { console.error("Error cargando acciones:", e); }
});async function cargarDatos(url) {
    const respuesta = await fetch(url);
    return await respuesta.json();
}

function dibujarTabla(contenedorId, datos, columnas) {
    const contenedor = document.getElementById(contenedorId);
    if (!datos || !datos.length) {
        contenedor.innerHTML = "<p>Sin datos disponibles</p>";
        return;
    }
    let html = "<table class='tabla'><thead><tr>";
    columnas.forEach(c => html += `<th>${c.label}</th>`);
    html += "</tr></thead><tbody>";
    datos.forEach(fila => {
        html += "<tr>";
        columnas.forEach(c => html += `<td>${fila[c.campo] ?? ""}</td>`);
        html += "</tr>";
    });
    html += "</tbody></table>";
    contenedor.innerHTML = html;
}

document.addEventListener("DOMContentLoaded", async () => {
    try {
        const prediccion = await cargarDatos("/reportes/api/prediccion-fallas");
        dibujarTabla("tabla-prediccion", prediccion, [
            { campo: "maquina", label: "Máquina" },
            { campo: "codigo", label: "Código" },
            { campo: "riesgo", label: "Riesgo" },
            { campo: "recomendacion", label: "Recomendación" },
        ]);
    } catch (e) { console.error("Error cargando predicción:", e); }

    try {
        const clustering = await cargarDatos("/reportes/api/clustering-maquinas");
        dibujarTabla("tabla-clustering", clustering, [
            { campo: "maquina", label: "Máquina" },
            { campo: "codigo", label: "Código" },
            { campo: "grupo", label: "Grupo" },
            { campo: "num_fallas", label: "Fallas" },
            { campo: "num_paros", label: "Paros" },
            { campo: "minutos_paro", label: "Min. Paro" },
            { campo: "produccion_total", label: "Producción" },
        ]);
    } catch (e) { console.error("Error cargando clustering:", e); }

    try {
        const acciones = await cargarDatos("/reportes/api/acciones-tiempos-muertos");
        dibujarTabla("tabla-acciones", acciones, [
            { campo: "causa", label: "Causa de paro" },
            { campo: "minutos_totales", label: "Min. totales" },
            { campo: "eventos", label: "Eventos" },
            { campo: "accion_recomendada", label: "Acción recomendada" },
        ]);
    } catch (e) { console.error("Error cargando acciones:", e); }
});