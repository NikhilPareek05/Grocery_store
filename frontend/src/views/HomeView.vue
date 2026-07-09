<script setup>
import Products from '@/components/Products.vue';
import Category from '../components/Category.vue'

const categories = [
  {name: 'Fruits', Description: 'Fresh and Organic Fruits', products: [{name:'Apple'},{name:'Banana'},{name:'Orange'}]},
  {name: 'Vegiatables',Description: 'Fresh and Organic Vegitables'},
  {name: 'Dairy',Description: 'Fresh and Organic Dairy'}
]

const category1 = {name: 'hdsjhf', Description: 'fnvnelrnker'}

</script>

<template>
<Category v-for="category in categories" :category="category" />
<Category :category="category1" />


</template>
