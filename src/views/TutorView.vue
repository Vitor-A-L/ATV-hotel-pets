<script setup>
import { onMounted, ref } from 'vue';
import { RouterLink } from 'vue-router';

const API_URL = 'http://localhost:3000';
const tutores = ref([]);
const erro = ref('');

async function carregarTutores() {
  erro.value = '';

  try {
    const resposta = await fetch(`${API_URL}/tutores`);
    if (!resposta.ok) {
      throw new Error('Não foi possível carregar os tutores.');
    }
    tutores.value = await resposta.json();
  } catch {
    erro.value = 'Não foi possível carregar os tutores.';
  }
}

async function excluirTutor(id) {
  if (!window.confirm('Deseja realmente excluir o tutor?')) {
    return;
  }

  erro.value = '';

  try {
    const resposta = await fetch(`${API_URL}/tutores/${id}`, {
      method: 'DELETE',
    });
    if (!resposta.ok) {
      throw new Error('Não foi possível excluir o tutor.');
    }
    await carregarTutores();
  } catch {
    erro.value = 'Não foi possível excluir o tutor.';
  }
}

onMounted(carregarTutores);
</script>

<template>
  <div>
    <header class="mb-4">
      <h1 class="text-2xl font-bold">Listagem de Tutores</h1>
      <p class="text-body-secondary mb-0">
        Listagem dos tutores cadastrados no sistema.
      </p>
    </header>

    <p
      v-if="erro"
      class="alert alert-danger"
      role="alert"
    >
      {{ erro }}
    </p>

    <RouterLink
      class="btn btn-outline-primary mb-3"
      to="/tutores/novo"
    >
      Novo tutor
    </RouterLink>

    <table class="table table-striped table-hover">
      <thead>
        <tr>
          <th>ID</th>
          <th>Nome</th>
          <th>Telefone</th>
          <th>Ações</th>
        </tr>
      </thead>
      <tbody>
        <tr
          v-for="tutor in tutores"
          :key="tutor.id"
        >
          <td>{{ tutor.id }}</td>
          <td>{{ tutor.nome }}</td>
          <td>{{ tutor.telefone }}</td>
          <td>
            <RouterLink
              class="btn btn-primary me-2"
              :to="`/tutores/${tutor.id}`"
            >
              Visualizar
            </RouterLink>
            <button
              class="btn btn-danger"
              type="button"
              @click="excluirTutor(tutor.id)"
            >
              Excluir
            </button>
          </td>
        </tr>
        <tr v-if="tutores.length === 0 && !erro">
          <td
            class="text-body-secondary"
            colspan="4"
          >
            Nenhum tutor cadastrado.
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
