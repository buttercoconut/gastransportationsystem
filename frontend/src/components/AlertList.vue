<template>
  <div class="alert-list">
    <h2>Alerts</h2>
    <ul>
      <li v-for="alert in alerts" :key="alert.id">
        {{ alert.timestamp }} - {{ alert.message }}
      </li>
    </ul>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue';

const alerts = ref([]);

onMounted(() => {
  const { $axios } = getCurrentInstance().appContext.config.globalProperties;
  // SSE for real-time alerts
  const eventSource = new EventSource('/alerts/stream');
  eventSource.onmessage = e => {
    const data = JSON.parse(e.data);
    alerts.value.unshift(data);
  };
});
</script>

<style scoped>
.alert-list {
  margin-bottom: 20px;
}
</style>
