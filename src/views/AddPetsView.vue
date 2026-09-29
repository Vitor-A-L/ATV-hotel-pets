<template>
  <div>
    <header class="mb-4">
      <h1 class="fs-2 fw-bold">Adicionar Pet</h1>
      <p class="text-body-secondary mb-0">Insira dados do Pet</p>
    </header>

    <div
      v-if="erro"
      class="alert alert-danger"
      role="alert"
    >
      {{ erro }}
    </div>

    <form
      class="row g-3"
      @submit.prevent="salvarPet"
    >
      <div class="col-md-6">
        <label
          for="nome"
          class="form-label"
        >
          Nome do Pet:
        </label>
        <input
          id="nome"
          v-model.trim="novoPet.nome"
          type="text"
          class="form-control"
          :disabled="salvando"
          required
        />
      </div>
      <div class="col-md-6">
        <label
          for="especie"
          class="form-label"
        >
          Espécie
        </label>
        <select
          id="especie"
          v-model="novoPet.especie"
          name="especie"
          class="form-select"
          :disabled="salvando"
          required
        >
          <option
            value=""
            disabled
          >
            Selecione a Espécie
          </option>
          <option value="Cachorro">Cachorro</option>
          <option value="Gato">Gato</option>
        </select>
      </div>
      <div class="col-md-6">
        <label
          for="tutor"
          class="form-label"
        >
          Tutor
        </label>
        <select
          id="tutor"
          v-model="novoPet.tutorId"
          name="tutorId"
          class="form-select"
          :disabled="salvando"
          required
        >
          <option
            value=""
            disabled
          >
            Selecione o Tutor
          </option>
          <option
            v-for="tutor in tutores"
            :key="tutor.id"
            :value="tutor.id"
          >
            {{ tutor.nome }}
          </option>
        </select>
      </div>
      <div class="col-12 d-flex gap-2">
        <button
          type="submit"
          class="btn btn-primary"
          :disabled="salvando || tutores.length === 0"
        >
          {{ salvando ? 'Salvando...' : 'Salvar Pet' }}
        </button>
        <RouterLink
          class="btn btn-secondary"
          to="/pets"
        >
          Cancelar
        </RouterLink>
      </div>
    </form>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue';
import { RouterLink, useRouter } from 'vue-router';

const router = useRouter();
const API_URL = 'http://localhost:3000';
const tutores = ref([]);
const erro = ref('');
const salvando = ref(false);
const novoPet = ref({
  nome: '',
  especie: '',
  tutorId: '',
});

async function carregarTutores() {
  try {
    const resposta = await fetch(`${API_URL}/tutores`);

    if (!resposta.ok) {
      throw new Error();
    }

    tutores.value = await resposta.json();
  } catch {
    erro.value = 'Não foi possível carregar os tutores.';
  }
}

async function salvarPet() {
  if (salvando.value) {
    return;
  }

  if (!novoPet.value.nome || !novoPet.value.especie || !novoPet.value.tutorId) {
    erro.value = 'Preencha o nome, a espécie e o tutor.';
    return;
  }

  erro.value = '';
  salvando.value = true;

  try {
    const resposta = await fetch(`${API_URL}/pets`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(novoPet.value),
    });

    if (!resposta.ok) {
      throw new Error();
    }

    await router.push('/pets');
  } catch {
    erro.value = 'Não foi possível salvar o pet. Tente novamente.';
  } finally {
    salvando.value = false;
  }
}

onMounted(carregarTutores);
</script>
