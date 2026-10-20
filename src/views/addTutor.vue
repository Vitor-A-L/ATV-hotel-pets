<script setup>
import { ref } from 'vue';
import { RouterLink, useRouter } from 'vue-router';

const API_URL = 'http://localhost:3000';
const router = useRouter();
const novoTutor = ref({
  nome: '',
  telefone: '',
});
const erro = ref('');

async function salvarTutor() {
  erro.value = '';

  try {
    const resposta = await fetch(`${API_URL}/tutores`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(novoTutor.value),
    });
    if (!resposta.ok) {
      throw new Error('Não foi possível cadastrar o tutor.');
    }
    await router.push('/tutores');
  } catch {
    erro.value = 'Não foi possível cadastrar o tutor.';
  }
}
</script>

<template>
  <div>
    <header class="mb-4">
      <h1 class="text-2xl font-bold">Cadastrar Tutor</h1>
      <p class="text-body-secondary mb-0">Cadastro de tutores no sistema.</p>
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
      :to="{ name: 'tutores' }"
    >
      Lista de tutores
    </RouterLink>

    <form
      class="row g-3"
      @submit.prevent="salvarTutor"
    >
      <div class="col-md-6">
        <label
          for="nome"
          class="form-label"
        >
          Nome
        </label>
        <input
          id="nome"
          v-model="novoTutor.nome"
          type="text"
          class="form-control"
          required
        />
      </div>

      <div class="col-md-6">
        <label
          for="telefone"
          class="form-label"
        >
          Telefone
        </label>
        <input
          id="telefone"
          v-model="novoTutor.telefone"
          type="tel"
          class="form-control"
          required
        />
      </div>

      <div class="col-12">
        <button
          class="btn btn-success"
          type="submit"
        >
          Salvar
        </button>
      </div>
    </form>
  </div>
</template>
