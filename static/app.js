function startScan() {
    let target = document.getElementById("target").value;
    let mode = document.getElementById("mode").value;

    fetch("/run-scan", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ target: target, mode: mode })
    })
    .then(res => res.json())
    .then(out => {
        let table = document.getElementById("scanTable");
        table.innerHTML = `
        <tr>
            <th>Address</th>
            <th>Port</th>
            <th>Protocol</th>
            <th>Status</th>
        </tr>`;

        out.scan_output.forEach(entry => {
            table.innerHTML += `
                <tr>
                    <td>${entry.address}</td>
                    <td>${entry.port_no}</td>
                    <td>${entry.proto}</td>
                    <td>${entry.state}</td>
                </tr>`;
        });
    });
}

function addRule() {
    let box = document.getElementById("ruleBox");
    box.innerHTML += `
        <div class="rule">
            <input placeholder="Source IP or *" class="src">
            <input placeholder="Port or *" class="prt">
            <input placeholder="Protocol or *" class="prtcl">
            <select class="act">
                <option value="allow">Allow</option>
                <option value="deny">Deny</option>
            </select>
        </div>
    `;
}
