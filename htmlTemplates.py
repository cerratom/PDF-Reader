css = '''
<style>
.chat-message {
    padding: 1.5rem; border-radius: 0.5rem; margin-bottom: 1rem; display: flex
}
.chat-message.user {
    background-color: #2b313e
}
.chat-message.bot {
    background-color: #475063
}
.chat-message .avatar {
  width: 20%;
}
.chat-message .avatar img {
  max-width: 78px;
  max-height: 78px;
  border-radius: 50%;
  object-fit: cover;
}
.chat-message .message {
  width: 80%;
  padding: 0 1.5rem;
  color: #fff;
}
'''

bot_template = '''
<div class="chat-message bot">
    <div class="avatar">
        <img src="https://media.licdn.com/dms/image/C4E03AQHMhfBjnombUw/profile-displayphoto-shrink_400_400/0/1584758447402?e=1692230400&v=beta&t=N-SIPrxOMa7MRzKMffcxcE6f5Rhxj9Cshc78StRVd_0"> 
    </div>
    <div class="message">{{MSG}}</div>
</div>
'''

user_template = '''
<div class="chat-message user">
    <div class="avatar">
        <img src="https://media.licdn.com/dms/image/C4D03AQHYrIaBx9hqCQ/profile-displayphoto-shrink_100_100/0/1516540981734?e=1692230400&v=beta&t=ESmMjE3frO3mh_QNLXykSukNIYvvNx296IyQ_vrWoCo">
    </div>    
    <div class="message">{{MSG}}</div>
</div>
'''