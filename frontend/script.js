let chart;

function initChart() {
    const ctx = document.getElementById('trafficChart').getContext('2d');

    chart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: [],
            datasets: [{
                label: 'Packet Rate',
                data: []
            }]
        }
    });
}

async function fetchData() {
    const res = await fetch('http://127.0.0.1:5000/data');
    const data = await res.json();

    // Update chart
    chart.data.labels.push('');
    chart.data.datasets[0].data.push(data.packet_rate);
    chart.update();

    // Update alerts
    document.getElementById("alerts").innerHTML =
        data.alerts.map(a => `<li>${a}</li>`).join("");

    // Update decision
    document.getElementById("decision").innerText = data.decision;

    // Update actions
    document.getElementById("actions").innerHTML =
        data.actions.map(a => `<li>${a}</li>`).join("");
}

initChart();
setInterval(fetchData, 2000);