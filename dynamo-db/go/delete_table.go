package main

import (
	"context"
	"fmt"
	"log"

	"github.com/aws/aws-sdk-go-v2/aws"
	"github.com/aws/aws-sdk-go-v2/config"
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

	// Define the Table input
	input := &dynamodb.DeleteTableInput{
		TableName: aws.String(tableName),
	}

	// Execute the command
	resp, err := client.DeleteTable(context.TODO(), input)
	if err != nil {
		log.Fatalf("failed to delete table: %v", err)
	}

	fmt.Printf("Table deletion initiated: %v\n", *resp.TableDescription.TableName)
}
