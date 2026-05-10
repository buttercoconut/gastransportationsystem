<template>
  <div class="sensor-dashboard">
    <h2>Sensor Dashboard</h2>
    <ul>
      <li v-for="sensor in sensors" :key="sensor.id">
        Sensor {{ sensor.id }}: {{ sensor.type }} - {{ sensor.value }} {{ sensor.unit }}
      </li>
    </ul>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue';

const sensors = ref([]);

onMounted(() => {
  const { $axios } = getCurrentInstance().appContext.config.globalProperties;
  $axios.get('/sensors').then(res => {
    sensors.value = res.data;
  });
});
</script>

<style scoped>
.sensor-dashboard {
  margin-bottom: 20px;
}
</style>
