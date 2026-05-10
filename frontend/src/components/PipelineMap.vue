<template>
  <div class="pipeline-map">
    <h2>Pipeline Map</h2>
    <div id="map" style="height: 400px;"></div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue';
import L from 'leaflet';
import 'leaflet/dist/leaflet.css';

const map = ref(null);

onMounted(() => {
  map.value = L.map('map').setView([37.5665, 126.9780], 7);
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '© OpenStreetMap contributors'
  }).addTo(map.value);

  // Fetch pipeline data and plot
  const { $axios } = getCurrentInstance().appContext.config.globalProperties;
  $axios.get('/pipelines').then(res => {
    res.data.forEach(pipeline => {
      const polyline = L.polyline(pipeline.coordinates, { color: 'blue' }).addTo(map.value);
      polyline.bindPopup(`Pipeline ${pipeline.id}`);
    });
  });
});
</script>

<style scoped>
.pipeline-map {
  margin-bottom: 20px;
}
</style>
