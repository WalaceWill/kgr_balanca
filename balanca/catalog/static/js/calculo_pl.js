document.addEventListener("DOMContentLoaded", function() {
    const pbField = document.querySelector("[id^='id_pb']");
    const taraField = document.querySelector("[id^='id_tara']");
    const descontoField = document.querySelector("[id^='id_desconto']");
    // readonly_fields são renderizados como <div class="readonly">...</div>
    // Seleciona o div que corresponde ao campo pl
    const plField = document.querySelector("div.readonly[name='pl']") 
                 || document.querySelector("div.readonly"); // fallback

    console.log("Campos encontrados:", pbField, taraField, descontoField, plField);

    function atualizarPL() {
        const pb = parseFloat(pbField?.value) || 0;
        const tara = parseFloat(taraField?.value) || 0;
        const desconto = parseFloat(descontoField?.value) || 0;

        const pl = pb - tara - desconto;
        if (plField) {
            plField.innerText = pl.toFixed(0); // atualiza o texto do div
        }
    }

    [pbField, taraField, descontoField].forEach(field => {
        if (field) field.addEventListener("input", atualizarPL);
    });
});
