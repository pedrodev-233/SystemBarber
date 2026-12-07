document.addEventListener("DOMContentLoaded", () => {
    const searchInput = document.getElementById("appointment-search");
    const appointmentList = document.getElementById("appointments-list");
    const totalCount = document.getElementById("total-count");
    const status = document.getElementById("dashboard-status");

    if (
        !(searchInput instanceof HTMLInputElement)
        || !(appointmentList instanceof HTMLTableSectionElement)
        || !(totalCount instanceof HTMLElement)
        || !(status instanceof HTMLElement)
    ) {
        return;
    }

    const rows = Array.from(appointmentList.querySelectorAll("tr"))
        .filter((row) => !row.querySelector(".schedule-empty"));
    const emptyRow = appointmentList.querySelector(".schedule-no-results");
    const total = rows.length;

    const normalize = (value) => value
        .normalize("NFD")
        .replace(/[\u0300-\u036f]/g, "")
        .toLocaleLowerCase("pt-BR")
        .trim();

    const updateResults = () => {
        const query = normalize(searchInput.value);
        let visibleCount = 0;

        rows.forEach((row) => {
            const matches = normalize(row.textContent || "").includes(query);
            row.hidden = !matches;
            if (matches) {
                visibleCount += 1;
            }
        });

        if (emptyRow instanceof HTMLTableRowElement) {
            emptyRow.hidden = total === 0 || visibleCount > 0;
        }

        if (total === 0) {
            status.textContent = "Nenhum agendamento cadastrado.";
            status.dataset.state = "empty";
        } else if (query && visibleCount === 0) {
            status.textContent = "Nenhum agendamento corresponde à busca.";
            status.dataset.state = "empty";
        } else {
            status.textContent = query
                ? `${visibleCount} de ${total} agendamento(s) encontrado(s).`
                : `${total} agendamento(s) carregado(s).`;
            delete status.dataset.state;
        }
    };

    totalCount.textContent = String(total);
    searchInput.addEventListener("input", updateResults);
    updateResults();
});
