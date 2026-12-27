document.querySelectorAll('.nav-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.tab-section').forEach(s => s.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById(btn.dataset.tab).classList.add('active');
  });
});

function setPreset(type) {
  if (type === 'safe') {
    document.getElementById('Temperature_C').value = 19.2;
    document.getElementById('Humidity_pct').value = 54.5;
    document.getElementById('TVOC_ppb').value = 180;
    document.getElementById('eCO2_ppm').value = 415;
    document.getElementById('Raw_H2').value = 13130;
    document.getElementById('Raw_Ethanol').value = 20180;
    document.getElementById('Pressure_hPa').value = 939.2;
    document.getElementById('PM1_0').value = 0.8;
    document.getElementById('PM2_5').value = 1.0;
    document.getElementById('hour').value = 10;
  } else {
    document.getElementById('Temperature_C').value = 29.8;
    document.getElementById('Humidity_pct').value = 38.4;
    document.getElementById('TVOC_ppb').value = 1650;
    document.getElementById('eCO2_ppm').value = 680;
    document.getElementById('Raw_H2').value = 12840;
    document.getElementById('Raw_Ethanol').value = 19580;
    document.getElementById('Pressure_hPa').value = 938.3;
    document.getElementById('PM1_0').value = 3.4;
    document.getElementById('PM2_5').value = 4.2;
    document.getElementById('hour').value = 22;
  }
}

document.getElementById('predict-form').addEventListener('submit', async (e) => {
  e.preventDefault();
  const payload = {
    Temperature_C: document.getElementById('Temperature_C').value,
    Humidity_pct: document.getElementById('Humidity_pct').value,
    TVOC_ppb: document.getElementById('TVOC_ppb').value,
    eCO2_ppm: document.getElementById('eCO2_ppm').value,
    Raw_H2: document.getElementById('Raw_H2').value,
    Raw_Ethanol: document.getElementById('Raw_Ethanol').value,
    Pressure_hPa: document.getElementById('Pressure_hPa').value,
    PM1_0: document.getElementById('PM1_0').value,
    PM2_5: document.getElementById('PM2_5').value,
    hour: document.getElementById('hour').value
  };

  const res = await fetch('/api/predict', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(payload)
  });
  const data = await res.json();
  const box = document.getElementById('result-box');
  box.style.display = 'flex';
  box.className = 'result-box ' + (data.prediction === 1 ? 'danger' : 'safe');
  document.getElementById('res-label').textContent = data.label;
  document.getElementById('res-label').style.color = data.prediction === 1 ? '#f72585' : '#00f5d4';
  document.getElementById('res-prob').textContent = `Probabilitas Bahaya Asap: ${data.probability}% | Confidence: ${data.confidence}%`;
  document.getElementById('res-cyclic').textContent = `Cyclic Time: sin=${data.cyclic_time.hour_sin}, cos=${data.cyclic_time.hour_cos}`;
});
