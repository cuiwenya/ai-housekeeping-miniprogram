App({
  globalData: {
    serverUrl: 'http://10.36.47.66:5000',   // 你的后端IP和端口，真机调试用局域网IP
    userId: null,
    userInfo: null
  },
  onLaunch() {
    // 模拟登录，获取user_id
    wx.login({
      success: () => {
        wx.request({
          url: this.globalData.serverUrl + '/api/login',
          method: 'POST',
          data: { code: 'mock_code' },
          success: (res) => {
            this.globalData.userId = res.data.user_id;
            wx.setStorageSync('userId', res.data.user_id);
          },
          fail: () => {
            // 若后端登录接口不存在，生成临时ID用于演示
            let tempId = wx.getStorageSync('tempUserId');
            if (!tempId) {
              tempId = Date.now();
              wx.setStorageSync('tempUserId', tempId);
            }
            this.globalData.userId = tempId;
          }
        });
      }
    });
  }
});