package main

import (
	"context"
	"fmt"
	"log"

	"github.com/aws/aws-sdk-go-v2/aws"
	"github.com/aws/aws-sdk-go-v2/config"
	"github.com/aws/aws-sdk-go-v2/feature/dynamodb/expression"
	"github.com/aws/aws-sdk-go-v2/service/dynamodb"
)

func main() {
	// Load the default AWS configuration
	cfg, err := config.LoadDefaultConfig(context.TODO(), config.WithRegion("us-east-1"))
	if err != nil {
		log.Fatalf("unable to load SDK config, %v", err)
	}

	// Create a new DynamoDB client
	client := dynamodb.NewFromConfig(cfg)

	tableName := "UsersTable"
	
	// Prepare update expressions
	update := expression.Set(expression.Name("Age"), expression.Value(30)).
		Set(expression.Name("City"), expression.Value("New York"))
	
	expr, err := expression.NewBuilder().WithUpdate(update).Build()
	if err != nil {
		log.Fatalf("failed to build expression: %v", err)
	}

	// Define the Table input
	input := &dynamodb.UpdateItemInput{
		TableName: aws.String(tableName),
		Key: map[string]types.AttributeValue{
			"UserId": &types.AttributeValueMemberS{Value: "user_123"},
		},
		ExpressionAttributeNames:  expr.Names(),
		ExpressionAttributeValues: expr.Values(),
		UpdateExpression:          expr.Update(),
		ReturnValues:              types.ReturnValueAllNew,
	}

	resp, err := client.UpdateItem(context.TODO(), input)
	if err != nil {
		log.Fatalf("failed to update item: %v", err)
	}

	fmt.Printf("Item updated successfully, result: %v\n", resp.Attributes)
}
