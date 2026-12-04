<script setup>
import { onMounted, ref } from 'vue';
import { useRoute } from 'vue-router';
import { consultarApi } from '@/services/hotelApi';

const route = useRoute();
const tutor = ref(null);
const erro = ref('');

async function carregarTutor() {
  try {
    const id = encodeURIComponent(route.params.id);
    tutor.value = await consultarApi(`/tutores/${id}`);
  } catch {
    erro.value = 'Não foi possível carregar o tutor.';
  }
}

onMounted(carregarTutor);
</script>

<template>
  <section v-if="erro">
    <p
      class="alert alert-danger"
      role="alert"
    >
      {{ erro }}
    </p>
  </section>

  <section v-else-if="tutor === null">
    <p>Carregando tutor...</p>
  </section>

  <section v-else>
    <h1>Dados do Tutor</h1>
    <p><strong>ID:</strong> {{ tutor.id }}</p>
    <p><strong>Nome:</strong> {{ tutor.nome }}</p>
    <p><strong>Telefone:</strong> {{ tutor.telefone }}</p>
  </section>
</template>
