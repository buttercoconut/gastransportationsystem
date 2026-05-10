<template>
  <div id="app">
    <h1>Gas Transportation System Dashboard</h1>
    <PipelineMap />
    <SensorDashboard />
    <AlertList />
  </div>
</template>

<script setup>
import PipelineMap from './components/PipelineMap.vue';
import SensorDashboard from './components/SensorDashboard.vue';
import AlertList from './components/AlertList.vue';
</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  margin: 0;
  padding: 20px;
}
</style>
