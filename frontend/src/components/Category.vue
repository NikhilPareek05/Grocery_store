<script setup>
import { ref } from 'vue';

import Products from '@/components/Products.vue'

// const category = {
//     name: 'Fruits',
//     Description: 'Fresh and Organic fruits'
// }

const props = defineProps(['category'])
console.log(props.category);
console.log(props.category.name);
console.log(props.category.Description);
console.log(props.category.products);


</script>

<template>
    <div class="container-fluid">
        <div class="row md-3">
            <div class="col-9">
                <h2>{{ category.name }}</h2>
                <p>{{ category.Description }}</p>

            </div>
            <div class="col-3">
                <button class="btn btn-primary">Edit</button>
                <button class="btn btn-danger">Delete</button>
            </div>
        </div>
        <div class="row md-3">
             <table>
                <thead>
                    <tr>
                        <th>Name</th>
                        <th>Actions</th>
                    </tr>
                </thead>
                <tbody>
                    <Products v-for="product in category.products" :key="product.name" :product="product"/>
                </tbody>
             </table>
        </div>
    </div>
</template>