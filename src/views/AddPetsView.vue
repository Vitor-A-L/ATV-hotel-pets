<template>
  <div>

  </div>
  <header class="mb-4">
    <h1 class="fs-2 fw-bold">Listagem de Pets</h1>
    <p class="text-body-secondary mb-0">
      Listagem dos Pets cadastrados no sistema
    </p>
  </header>

  <RouterLink class="btn btn-primary" :to="{ name: 'NewPet' }">
    Adicionar Pet
  </RouterLink>
</template>
