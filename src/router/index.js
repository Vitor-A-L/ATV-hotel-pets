import { createRouter, createWebHistory } from 'vue-router';

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      redirect: '/pets',
    },
    {
      path: '/pets',
      name: 'Pets',
      component: () => import('../views/PetsView.vue'),
    },
    {
      path: '/pets/novo',
      name: 'NewPet',
      component: () => import('../views/AddPetsView.vue'),
    },
    {
      path: '/tutores',
      name: 'tutores',
      component: () => import('../views/TutorView.vue'),
    },
    {
      path: '/tutores/novo',
      name: 'novo-tutor',
      component: () => import('../views/addTutor.vue'),
    },
    {
      path: '/tutores/:id',
      name: 'detalhes-tutor',
      component: () => import('../views/TutorDetailsView.vue'),
    },
  ],
});

export default router;
