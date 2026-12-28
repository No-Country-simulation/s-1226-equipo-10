// PULSEGO - DETALLE DE ALERTA

document.addEventListener("DOMContentLoaded", () => {

    const form = document.getElementById("alert-form");
    const discardButton = document.getElementById("discard-action");
    const message = document.getElementById("action-message");

    // Solo se ejecuta en detalle-alerta.html
    if (!form || !discardButton || !message) return;

    form.addEventListener("submit", (event) => {
        event.preventDefault();

        const selected = form.querySelector(
            'input[name="action"]:checked'
        );

        if (!selected) {
            message.textContent = "Seleccioná una acción.";
            return;
        }

        message.textContent =
            "Ajuste seleccionado correctamente (demostración).";
    });

    discardButton.addEventListener("click", () => {
        const note = document.getElementById("decision");

        if (!note.value.trim()) {
            message.textContent =
                "Escribí un motivo para descartar la alerta.";
            note.focus();
            return;
        }

        message.textContent =
            "Alerta descartada (demostración).";
    });

});
// =====================================
// PULSEGO - CARGA DE DATOS
// =====================================

document.addEventListener("DOMContentLoaded", () => {

    const fileInput = document.getElementById("csv-files");
    const selectButton = document.getElementById("select-files");
    const dropzone = document.getElementById("dropzone");
    const message = document.getElementById("upload-message");
    const confirmButton = document.getElementById("confirm-upload");
    const validationTable = document.getElementById("validation-table");
    const templateLink = document.getElementById("download-template");

    if (!fileInput || !selectButton || !dropzone) return;

    let selectedFiles = [];

    // ABRIR SELECTOR DE ARCHIVOS
    selectButton.addEventListener("click", () => {
        fileInput.click();
    });

    // SELECCIONAR ARCHIVOS
    fileInput.addEventListener("change", () => {
        handleFiles(fileInput.files);
    });

    // ARRASTRAR ARCHIVOS
    dropzone.addEventListener("dragover", (event) => {
        event.preventDefault();
        dropzone.classList.add("dragover");
    });

    dropzone.addEventListener("dragleave", () => {
        dropzone.classList.remove("dragover");
    });

    dropzone.addEventListener("drop", (event) => {
        event.preventDefault();
        dropzone.classList.remove("dragover");
        handleFiles(event.dataTransfer.files);
    });

    function handleFiles(files) {
        selectedFiles = Array.from(files).filter(file =>
            file.name.toLowerCase().endsWith(".csv")
        );

        if (selectedFiles.length === 0) {
            message.textContent = "Seleccioná archivos CSV válidos.";
            return;
        }

        message.textContent =
            `${selectedFiles.length} archivo(s) CSV seleccionado(s).`;

        validationTable.innerHTML = "";

        selectedFiles.forEach(file => {
            const row = document.createElement("tr");

            const nameCell = document.createElement("td");
            nameCell.textContent = file.name;

            const rowsCell = document.createElement("td");
            rowsCell.textContent = "—";

            const statusCell = document.createElement("td");
            const badge = document.createElement("span");
            badge.className = "badge warning";
            badge.textContent = "● Pendiente de validar";
            statusCell.appendChild(badge);

            const detailCell = document.createElement("td");
            detailCell.textContent = "Archivo seleccionado";

            row.append(nameCell, rowsCell, statusCell, detailCell);
            validationTable.appendChild(row);
        });
    }

    // CONFIRMAR CARGA
    confirmButton.addEventListener("click", () => {
        if (selectedFiles.length === 0) {
            message.textContent =
                "Primero seleccioná al menos un archivo CSV.";
            return;
        }

        message.textContent =
            "Archivos confirmados (demostración). No se enviaron a un servidor.";
    });

    // DESCARGAR PLANTILLA CSV DE EJEMPLO
    templateLink.addEventListener("click", (event) => {
        event.preventDefault();

        const csv = "fecha,sede,especialidad,turnos,capacidad\n" +
                    "2026-12-21,Central,Cardiología,120,100\n";

        const blob = new Blob([csv], {
            type: "text/csv;charset=utf-8"
        });

        const url = URL.createObjectURL(blob);
        const link = document.createElement("a");

        link.href = url;
        link.download = "plantilla_pulsego.csv";
        link.click();

        URL.revokeObjectURL(url);
    });

});
// =====================================
// PULSEGO - USUARIOS Y ROLES
// =====================================

document.addEventListener("DOMContentLoaded", () => {

    const searchInput = document.getElementById("search-users");
    const roleFilter = document.getElementById("filter-role");
    const siteFilter = document.getElementById("filter-site");
    const statusFilter = document.getElementById("filter-status");

    const tableBody = document.getElementById("users-table-body");
    const inviteButton = document.getElementById("invite-user");
    const message = document.getElementById("users-message");

    if (!searchInput || !tableBody) return;

    function filterUsers() {

        const search = searchInput.value.toLowerCase().trim();
        const role = roleFilter.value;
        const site = siteFilter.value;
        const status = statusFilter.value;

        const rows = tableBody.querySelectorAll("tr");
        let visibleCount = 0;

        rows.forEach(row => {

            const text = row.textContent.toLowerCase();
            const rowRole = row.dataset.role;
            const rowSite = row.dataset.site;
            const rowStatus = row.dataset.status;

            const matchesSearch = text.includes(search);
            const matchesRole =
                role === "todos" || rowRole === role;

            const matchesSite =
                site === "todos" ||
                rowSite === site ||
                rowSite === "todos";

            const matchesStatus =
                status === "todos" || rowStatus === status;

            const visible =
                matchesSearch &&
                matchesRole &&
                matchesSite &&
                matchesStatus;

            row.hidden = !visible;

            if (visible) visibleCount++;
        });

        message.textContent =
            `${visibleCount} usuario(s) encontrado(s).`;
    }

    searchInput.addEventListener("input", filterUsers);
    roleFilter.addEventListener("change", filterUsers);
    siteFilter.addEventListener("change", filterUsers);
    statusFilter.addEventListener("change", filterUsers);

    inviteButton.addEventListener("click", () => {
        message.textContent =
            "La invitación de usuarios estará disponible al conectar el sistema.";
    });

});