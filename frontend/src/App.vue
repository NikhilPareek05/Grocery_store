<script setup>
import { RouterLink, RouterView } from 'vue-router';
import { computed } from 'vue';
import { useMessageStore } from './stores/counter.js';
import { useAuthStore } from '@/stores/auth.js'


const message_store = useMessageStore();
const auth_store = useAuthStore();

const ErrorMessages = computed(() => {
  return message_store.errorMessages;

});

const displayEmail = computed(() => {
  return auth_store.getUserEmail();
})

async function logout(){
  const token = auth_store.getAuthToken();
  const response = await fetch('http://127.0.0.1:5000/api/logout', {
    method: 'POST',
    headers: {
      'content-type': 'application/json',
      'Authentication-Token': token
    }
 
  });
  if(!response.ok){
    message_store.updateErrorMessages('Logout failed');
    return;
  }
  else{
    const data = await response.json();
    message_store.updateErrorMessages(data.message);
    auth_store.clearAuthToken();
    return;
  }
}



</script>

<template>
<div class="container"> 
  <nav class="navbar navbar-expand-lg navbar-light bg-light">

    <div class="container-fluid">

      <RouterLink class="navbar-brand" to="/">Grocery Store</RouterLink>

      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarSupportedContent" aria-controls="navbarSupportedContent" aria-expanded="false" aria-label="Toggle navigation">
        <span class="navbar-toggler-icon"></span>
      </button>
      <div class="collapse navbar-collapse" id="navbarSupportedContent">
        <ul class="navbar-nav me-auto mb-2 mb-lg-0">
          <li class="nav-item" v-if="!auth_store.isAuthenticated">
            <RouterLink class="nav-link active" to="/login">Login</RouterLink>
          </li>
          <li class="nav-item" v-if="!auth_store.isAuthenticated">
            <RouterLink class="nav-link" to="/register">Register</RouterLink>
          </li>


       

          <li class = "nav-item" v-if = "auth_store.isAuthenticated">
            <p class="nav-link">welcome {{ displayEmail }}</p>
          </li>

          <li class = "nav-item" v-if = "auth_store.isAuthenticated">
            <a class="nav-link" v-on:click= "logout">Logout</a>
          </li>


        </ul>
        <form class="d-flex">
          <input class="form-control me-2" type="search" placeholder="Search" aria-label="Search">
          <button class="btn btn-outline-success" type="submit">Search</button>
        </form>
      </div>
    </div>
  </nav>
  <div class="container-fluid">
    <p class="text-center mt-3" v-if ="ErrorMessages">{{ ErrorMessages }}</p>
  </div> 



  <RouterView/>
</div>
</template>

<style scoped>

</style>
