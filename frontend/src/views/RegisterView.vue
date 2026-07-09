<template>
<div class="container-fluid">
    <div class="row justify-content-center mt-3">
        <div class="col-6 clign-items-center">
            <h1>Register</h1>
            <form @submit.prevent = "register">
                <div class="mb-3">
                    <label for="exampleInputEmail1" class="form-label">Email address</label>
                    <input type="email" class="form-control" id="exampleInputEmail1" aria-describedby="emailHelp" v-model="email" v-on:input="checkEmailAvailability">
                    <div id="emailHelp" class="form-text" v-if = "checkEmailMessage" >{{ checkEmailMessage }}</div>

                </div>
                <div class="mb-3">
                    <label for="exampleInputPassword1" class="form-label">Password</label>
                    <input type="password" class="form-control" id="exampleInputPassword1" v-model="password" @input="validatePassword">
                    <div id="emailHelp" class="form-text" v-if = "passwordError" >{{ passwordError }}</div>
                </div>
                <button type="submit" class="btn btn-primary">Submit</button>
            </form>
        </div>
    </div>    
</div>

</template>

<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';

const router = useRouter();

const email = ref('');
const password = ref('');

const passwordError = ref('');

const checkEmailMessage = ref('');

const validatePassword = () => {
    if(password.value.length < 6){
        passwordError.value = 'Password must be at least 6 characters long';
        return false;
    }
    else{
        passwordError.value = '';
        return true;
    }
}


async function register(){
    if(!validatePassword){
        alert('Invalid Password length');
        return;
    }
    if(checkEmailMessage.value !== 'Email address is available'){
        alert('Use a valid email address')
        return;
    }
    const user = {
        email: email.value,
        password: password.value
    }

    const response = await fetch('http://127.0.0.1:5000/api/register',{
        method: 'POST',
        headers: {
            'content-type': 'application/json'
        },
        body: JSON.stringify(user)
    });

    if(!response.ok){
        const errorData = await response.json();
        alert(`Registration failed: ${errorData.message}`);
    }
    else{
        const data = await response.json();
        alert(data.message);
        console.log(data);
        router.push('/login');
    }

}


function checkEmailAvailability(){
    fetch('http://127.0.0.1:5000/api/check-email',{
        method: "POST",
        headers: {
            'content-type': 'application/json'
        },
        body: JSON.stringify({email: email.value})
    }).then(response => {
        if(response.ok){
            return response.json();
        }else{
            console.error('Error checking email availability');
        }
        
    }).then(data => {
        if(data.available){
            checkEmailMessage.value = 'Email address is available';
        }
        else{
            checkEmailMessage.value = 'Email address already taken';
        }

    })
}


</script>