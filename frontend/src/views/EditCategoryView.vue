<script setup>
import { onMounted, ref } from 'vue';
import { useRoute } from 'vue-router';

const route = useRoute();

const category = ref({
    name: '',
    description: ''
});

onMounted(() => {
    console.log('Compnonent mounted');
    console.log('Category ID:',route.params.id);

    fetch('http://127.0.0.1:5000/api/categories/' + route.params.id,{
        method: 'GET',
        headers: {
            'Content-Type': 'application/json'
        }
    }).then(response => {
        if(response.ok){
            return response.json();
        }else{
            console.error('Error fetching category data');
        }
    }).then(data => {
        console.log('category data:', data);
        category.value.name = data.name;
        category.value.description = data.description;
    })

})

</script>

<template>
    <form>
        <h1>Edit Category</h1>
        <div>
            <label for="name">Category Name:</label>
            <input type = "text" id="name" v-model="category.name" />
        </div>
        <div>
            <label for="description">Category Description:</label>
            <textarea id="description" v-model ="category.description" >{{ category.description }}</textarea>
        </div>
        <button type="submit">Save Changes</button>
    </form>
</template>