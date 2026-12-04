<script setup>
import { onMounted, ref } from 'vue';
import { RouterLink } from 'vue-router';
import { consultarApi } from '@/services/hotelApi';

const pets = ref([]);
const tutores = ref([]);
const erro = ref('');

async function carregarDados() {
  try {
    const [listaPets, listaTutores] = await Promise.all([
      consultarApi('/pets'),
      consultarApi('/tutores'),
    ]);
    pets.value = listaPets;
    tutores.value = listaTutores;
  } catch {
    erro.value = 'Não foi possível carregar os pets e seus tutores.';
  }
}
onMounted(carregarDados);

function nomeDoTutor(tutorId) {
  for (const tutor of tutores.value) {
    if (String(tutor.id) === String(tutorId)) {
      return tutor.nome;
    }
  }
  return 'Tutor não encontrado';
}
</script>
<template>
  <div>
    <header class="mb-4">
      <h1 class="text-2xl font-bold">Listagem de Pets</h1>
      <p class="text-body-secondary mb-0">
        Listagem dos Pets cadastrados no sistema.
      </p>
    </header>
    <p v-if="erro" class="alert alert-danger" role="alert">{{ erro }}</p>
    <table v-else class="table table-striped table-hover">
      <thead>
        <tr>
          <th>ID</th>
          <th>Nome</th>
          <th>Espécie</th>
          <th>Tutor</th>
        </tr>
      </thead>
      <tbody>
        <tr
          v-for="pet in pets"
          :key="pet.id"
        >
          <td>{{ pet.id }}</td>
          <td>{{ pet.nome }}</td>
          <td>{{ pet.especie }}</td>
          <td>{{ nomeDoTutor(pet.tutorId) }}</td>
        </tr>
      </tbody>
    </table>
  </div>
  <RouterLink
    class="btn btn-primary"
    :to="{ name: 'NewPet' }"
  >
    Adicionar Pet
  </RouterLink>
</template>
