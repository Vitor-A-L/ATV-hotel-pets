<script setup>
import { onMounted, ref } from 'vue';
import { useRoute } from 'vue-router';

const API_URL = 'http://localhost:3000';
const route = useRoute();
const tutor = ref(null);
const erro = ref('');

async function carregarTutor() {
  try {
    const resposta = await fetch(`${API_URL}/tutores/${route.params.id}`);
    if (!resposta.ok) {
      throw new Error('Não foi possível carregar o tutor.');
    }
    tutor.value = await resposta.json();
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
